# Лаборатори №12 — Загварт суурилсан тест ба mini model checker

**Оюутан:** М.Наранбат  
**Код:** B242270801  
**Java:** `openjdk version "17.0.21.1" 2026-11-17`  
**Maven:** `Apache Maven 3.9.15 (98b2cdbfdb5f1ac8781f537ea9acccaed7922349)`  
Бүрэн командын гаралт: `results/java-version.txt`, `results/mvn-version.txt`.

## А хэсэг — FSM загвар

```mermaid
stateDiagram-v2
    [*] --> IDLE : new(n>0)
    [*] --> SOLD_OUT : new(n=0)
    IDLE --> READY : insertCoin / true
    IDLE --> IDLE : ejectCoin / false
    IDLE --> IDLE : turnCrank / false
    IDLE --> IDLE : refill(n>0) / нэмнэ
    READY --> READY : insertCoin / false
    READY --> IDLE : ejectCoin / true, coin буцаана
    READY --> IDLE : turnCrank [gumballs>1] / true, нэг бохь гаргана
    READY --> SOLD_OUT : turnCrank [gumballs==1] / true, сүүлийн бохь гаргана
    READY --> READY : refill(n>0) / нэмнэ
    SOLD_OUT --> SOLD_OUT : insertCoin / false, зоос буцаана
    SOLD_OUT --> SOLD_OUT : ejectCoin / false
    SOLD_OUT --> SOLD_OUT : turnCrank / false
    SOLD_OUT --> IDLE : refill(n>0) / нэмнэ
    note right of IDLE : refill(n<=0) бүх төлөвт өөрчлөлтгүй (false)
```

Хүснэгтэд 13 шилжилтийн ангиллыг тусад нь авч үзсэн: IDLE 4, READY 5 (turnCrank-ийн хоёр guard тусдаа), SOLD_OUT 4. `refill(n<=0)` нь бүх төлөвт өөрчлөлтгүй бөгөөд хүснэгтэд тайлбарлагдсан.

## B хэсэг — Шилжилтийн тестүүд

| № | Эх төлөв | Event / Guard | Очих төлөв | Тест |
|---:|---|---|---|---|
| 1 | IDLE | insertCoin | READY | idleInsertCoinMovesToReady |
| 2 | IDLE | ejectCoin | IDLE | idleEjectCoinIsIgnored |
| 3 | IDLE | turnCrank | IDLE | idleTurnCrankIsIgnored |
| 4 | IDLE | refill(n>0) | IDLE | idleRefillAddsGumballs |
| 5 | READY | insertCoin | READY | readyInsertCoinIsIgnored |
| 6 | READY | ejectCoin | IDLE | readyEjectCoinReturnsToIdle |
| 7 | READY | turnCrank [gumballs>1] | IDLE | readyTurnCrankWithMoreThanOneGumballReturnsToIdle |
| 8 | READY | turnCrank [gumballs==1] | SOLD_OUT | readyTurnCrankWithLastGumballMovesToSoldOut |
| 9 | READY | refill(n>0) | READY | readyRefillAddsGumballsAndKeepsReady |
| 10 | SOLD_OUT | insertCoin | SOLD_OUT | soldOutInsertCoinIsReturned |
| 11 | SOLD_OUT | ejectCoin | SOLD_OUT | soldOutEjectCoinIsIgnored |
| 12 | SOLD_OUT | turnCrank | SOLD_OUT | soldOutTurnCrankIsIgnored |
| 13 | SOLD_OUT | refill(n>0) | IDLE | soldOutRefillReturnsToIdle |

Нэмэлтээр initial state-ийн хоёр тест болон `refill(0/-1)` no-op тест бий.

**Юу батлав:** тестүүд нь тодорхойлсон 13 шилжилт тус бүрийг бие даан ажиллуулж, тухайн event-ийн үр дүн болон үндсэн төлөв/үлдэгдлийг батална. **Юу баталж чадахгүй:** тестийн сонгосон замаар дайраагүй бүх боломжит event дараалалд I1–I3 үргэлж үнэн гэдгийг дангаараа нотлохгүй. B-ийн бодит Maven summary: <!-- B-SUMMARY -->
[INFO] Tests run: 16, Failures: 0, Errors: 0, Skipped: 0

## C хэсэг — Bounded model checker

`ExplorerTest` нь iterative deepening ашиглан гүн 0,1,2,3,4,5 дарааллыг, эхний бохь 0,1,3 гэсэн гурван утга тус бүр дээр бүрэн шалгана. Дөрвөн event: insertCoin, ejectCoin, turnCrank, refill(2). Нийт `(1+4+16+64+256+1024)*3 = 4095` гүйцэтгэл шалгана. Шалгалт зөрчил олсон ч бүх дарааллыг үргэлжлүүлэн шалгаж, хамгийн богино counterexample-ийг хадгална.

Starter хувилбарын бодит checker үр дүн:
- Тоо: <!-- C-COUNT -->
Checked executions: 4095
- Зөрчилтэй дараалал: <!-- C-VIOLATIONS -->
Invariant-violating executions: 690
- Хамгийн богино сөрөг жишээ: <!-- C-COUNTEREXAMPLE -->
Shortest counterexample: initial=1; sequence=insertCoin -> turnCrank; invariant=I3

B хэсгийн тестүүд turnCrank-ийн дараа state, gumballs, dispensed-ийг шалгасан боловч `hasCoin`-ийг шууд assert хийгээгүй тул нууц I3 зөрчлийг алдсан. Checker нь төлөвийн эцсийн утгуудыг I1–I3-тай харьцуулснаар илрүүлнэ.

## D хэсэг — Регресс ба засвар

D1 үед checker-ийн counterexample-ийг тусдаа JUnit regression test болгож нэмээд source-ийг өөрчлөхөөс өмнө улаан болохыг шалгана. D1 red summary: <!-- D-RED -->
[ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0

D2 үед `turnCrank()` дотор бохь гарсны дараа `hasCoin=false` болгоно. Энэ нь зоос зарцуулагдсан гэдгийг төлөвийн өөрчлөлттэй уялдуулж I3-ыг сэргээнэ. Source-ийн өөрчлөлт зөвхөн D2 commit-д хийгдэнэ.

Засварын дараах checker: <!-- D-CLEAN -->
Checked executions: 4095  
Эцсийн бүх тест: <!-- D-FINAL -->
[INFO] Tests run: 18, Failures: 0, Errors: 0, Skipped: 0

**“Гүн 5-д зөрчилгүй” гэдэг нь бүрэн алдаагүй гэсэн баталгаа биш.** Энэ нь зөвхөн сонгосон дөрвөн event, гурван эхлэлийн бохь, 0–5 хүртэлх хязгаарлагдмал урттай бүх дараалалд шалгасан гэсэн үг. Гүн 5-аас урт дараалал, өөр event/өгөгдлийн хүрээ болон загварт тусгагдаагүй шинжүүд энэ баталгааны гадна үлдэнэ.

## Дүгнэлт

Загварт суурилсан тест нь FSM-ийн шилжилт бүрийг нэрлэж, тухайн шилжилтийг тусдаа тестээр баталгаажуулахад тусалсан. Энэ арга нь шилжилтийн хамралтыг хэмжихэд ойлгомжтой боловч бүх боломжит дарааллыг шалгахгүй. Инвариант шалгалт нь төлөвийн хувьсагчдын хоорондын хамаарлыг бүх хязгаарлагдмал дараалал дээр шалгаж, энгийн тестийн багцад харагдаагүй зөрчлийг илрүүлсэн. Энэ лабораторид I3 буюу зоосны төлөв ба READY төлөвийн уялдаа алдагдсан нь counterexample-ээр илэрсэн. Загвараас тест гаргах нь “ямар шилжилт ажиллаж байна вэ?” гэдэгт, model checking нь “бүх шалгасан замд шинж чанар хадгалагдаж байна уу?” гэдэгт хариулдаг. TLA+ зэрэг багаж энэ санааг илүү том төлөвийн орон зай, concurrency, temporal property, state-space reduction болон илүү нарийн invariant дээр хэрэгжүүлэх боломж олгоно. Бounded checker-ийн үр дүн нь зөвхөн сонгосон хязгаар доторх нотолгоо бөгөөд хязгааргүй бүх гүйцэтгэлийн алдаагүйг батлахгүй.

## Эх сурвалж ба ажиллуулах команд

Starter-ийн файлын толгойн спецификаци нь энэ лабораторийн FSM ба invariant-ийн эх сурвалж. Бүх бодит командын гаралт `results/` дотор хадгалагдана.

```bash
mvn clean test
mvn -Dtest=ExplorerTest test
```

**Цэвэр clone шалгалт:** GitHub Actions тусдаа шинэ хавтас руу public repository-г дахин clone хийж `mvn clean test` ажиллуулсан. Бодит гаралт `results/mvn-test-clean-clone.txt` файлд хадгалагдсан бөгөөд 18 тест бүгд амжилттай.  
**Git commit-ийн дараалал:** Starter → A → B → C → D1 → D2. Тестийн гаралтын файл бүр тухайн үеийн бодит Maven ажиллуулалтаас үүснэ.
