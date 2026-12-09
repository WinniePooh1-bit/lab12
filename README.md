# Лаборатори 12 — Загварт суурилсан тест ба model checker

**Оюутан:** М.Наранбат  
**Оюутны код:** B242270801

**Ашигласан орчин**
- Java: `openjdk version "17.0.21.1" 2026-11-17`
- Maven: `Apache Maven 3.9.15 (98b2cdbfdb5f1ac8781f537ea9acccaed7922349)`

Хувилбар шалгасан командын бүтэн гаралт `results/java-version.txt`, `results/mvn-version.txt` файлд байгаа.

## А. Бохь зарагч машины төлөвийн загвар

Эхлээд машины боломжит төлөвүүд болон хэрэглэгчийн үйлдэл бүрийн дараа юу болохыг загварчилсан. Машин бохьтой үедээ `IDLE` төлөвөөс эхэлнэ. Бохьгүй бол шууд `SOLD_OUT` төлөвт орно. Зоос хийхэд `READY` болж, зоос буцаахад `IDLE` рүү шилжинэ.

```mermaid
stateDiagram-v2
    [*] --> IDLE : new(n>0)
    [*] --> SOLD_OUT : new(n=0)
    IDLE --> READY : insertCoin / true
    IDLE --> IDLE : ejectCoin / false
    IDLE --> IDLE : turnCrank / false
    IDLE --> IDLE : refill(n>0) / нэмнэ
    READY --> READY : insertCoin / false
    READY --> IDLE : ejectCoin / true, зоос буцаана
    READY --> IDLE : turnCrank [gumballs>1] / true, нэг бохь гаргана
    READY --> SOLD_OUT : turnCrank [gumballs==1] / true, сүүлийн бохь гаргана
    READY --> READY : refill(n>0) / нэмнэ
    SOLD_OUT --> SOLD_OUT : insertCoin / false, зоос буцаана
    SOLD_OUT --> SOLD_OUT : ejectCoin / false
    SOLD_OUT --> SOLD_OUT : turnCrank / false
    SOLD_OUT --> IDLE : refill(n>0) / нэмнэ
    note right of IDLE : refill(n<=0) бүх төлөвт өөрчлөлтгүй (false)
```

Загварт нийт 13 шилжилт байна: `IDLE` төлөвөөс 4, `READY` төлөвөөс 5, `SOLD_OUT` төлөвөөс 4. `READY + turnCrank` үед үлдсэн бохь нэгээс олон эсэхээс хамаарч хоёр өөр төлөвт шилждэг тул энэ үйлдлийг хоёр шилжилт болгон тооцсон. `refill(n<=0)` үед машин ямар ч төлөвт байсан өөрчлөлт орохгүй.

## Б. Шилжилт бүрийг шалгах тестүүд

Шилжилт бүрд тусдаа тест бичсэн. Тестийн өмнө шаардлагатай төлөвт хүргэх богино үйлдлүүдийг хийж, дараа нь шалгаж байгаа event-ийг ажиллуулсан. Ингэснээр аль шилжилт дээр асуудал гарсныг тестийн нэрнээс шууд харах боломжтой.

| № | Эхлэл | Үйлдэл / нөхцөл | Дараах төлөв | Тестийн метод |
|---:|---|---|---|---|
| Э1 | Машин үүсгэх, n>0 | Эхлэх төлөв | IDLE | initialPositiveGumballsStartsIdle |
| Э2 | Машин үүсгэх, n=0 | Эхлэх төлөв | SOLD_OUT | initialZeroGumballsStartsSoldOut |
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

Мөн `refill(0)` болон `refill(-1)` үед юу ч өөрчлөгдөхгүйг шалгах тест нэмсэн. Ингэснээр эхлэлийн хоёр нөхцөл, 13 үндсэн шилжилт, буруу refill утгуудыг хамруулсан. B хэсгийн Maven ажиллуулалтаар **16 тест амжилттай, алдаагүй** болсон:

<!-- B-SUMMARY -->
[INFO] Tests run: 16, Failures: 0, Errors: 0, Skipped: 0

Энэ үр дүн нь тестээр бэлтгэсэн төлөвүүд дээрх шилжилтүүд хүлээсэн үр дүнтэй байгааг харуулж байна. Харин зөвхөн эдгээр тест амжилттай боллоо гээд ямар ч урттай бүх үйлдлийн дараалалд машины инвариантууд хадгалагдана гэж хэлж болохгүй. Үүнийг дараагийн хэсэгт тусад нь шалгасан.

## В. Бүх богино дарааллыг шалгах нь

Энэ хэсэгт `ExplorerTest` бичиж, дөрвөн үйлдлийн бүх боломжит дарааллыг гүн 0-ээс 5 хүртэл шалгасан. Эхлэх бохины тоог 0, 1, 3 гэж авч үзэв. Шалгалтад `insertCoin`, `ejectCoin`, `turnCrank`, `refill(2)` гэсэн үйлдлүүд орсон.

Шалгах ёстой гурван инвариант:
- **I1:** бохины үлдэгдэл 0-ээс бага болохгүй.
- **I2:** машин `SOLD_OUT` төлөвтэй байх нь бохины үлдэгдэл 0 байхтай яг тэнцүү.
- **I3:** зоос машинд байгаа эсэх нь `READY` төлөвтэй яг тохирч байх ёстой.

Ингээд нийт `(1 + 4 + 16 + 64 + 256 + 1024) × 3 = 4095` гүйцэтгэл шалгагдана. Хайлтыг гүнээр нь өсгөж явуулсан учраас эхэлж олдсон зөрчил нь хамгийн богино дараалал болно.

Starter код дээр ажиллуулсан бодит үр дүн:

<!-- C-COUNT -->
Checked executions: 4095

<!-- C-VIOLATIONS -->
Invariant-violating executions: 690

Хамгийн богино жишээ:

<!-- C-COUNTEREXAMPLE -->
Shortest counterexample: initial=1; sequence=insertCoin -> turnCrank; invariant=I3

Энэ дараалалд эхлээд зоос хийж `READY` төлөвт орно. Дараа нь бохь гаргах үед төлөв болон үлдэгдэл шинэчлэгддэг ч `hasCoin` талбар хуучин утгаараа үлдэж байв. Ингэснээр I3 зөрчигдсөн. Б хэсгийн тестүүд энэ тохиолдолд төлөв, бохины тоо, гаргасан бохины тоог шалгасан боловч `hasCoin`-ийг шалгаагүй учраас алдааг анзаараагүй.

## Г. Алдааг засаж, дахин шалгах нь

Checker-ээс олдсон дарааллыг энгийн JUnit regression тест болгон нэмсэн. Эх кодыг засахаас өмнө дангаар нь ажиллуулахад энэ тест унасан. Бодит гаралт:

<!-- D-RED -->
[ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0

Алдааны шалтгаан нь `turnCrank()` дотор бохь гарсны дараа `hasCoin` утгыг `false` болгоогүй явдал байв. D2 commit дээр энэ мөрийг нэмсэн. Ингэснээр зоос бохь гаргахад зарцуулагдаж, машины төлөвтэй зөрөхгүй болсон.

Засварын дараа checker-ийг дахин ажиллуулахад:

<!-- D-CLEAN -->
Checked executions: 4095

Зөрчилтэй дараалал: **0**.

Бүх тестийг дахин ажиллуулахад:

<!-- D-FINAL -->
[INFO] Tests run: 18, Failures: 0, Errors: 0, Skipped: 0

**Гүн 5 хүртэл зөрчил олдоогүй гэдэг нь машиныг ямар ч нөхцөлд алдаагүй гэж бүрэн баталж байгаа хэрэг биш.** Энэ нь зөвхөн сонгосон дөрвөн үйлдэл, 0/1/3 эхлэх бохины тоо, тав хүртэлх урттай дарааллуудыг шалгасан үр дүн юм. Үүнээс урт дараалал эсвэл загварт оруулаагүй өөр нөхцөлд асуудал гарах боломжийг энэ шалгалт үгүйсгэхгүй.

## Дүгнэлт

Энэ лабораторийн эхний хэсэгт машины төлөв болон үйлдлүүдийг зураглаж, шилжилт бүрийг тусдаа тестээр шалгаж сурлаа. Ийм тестүүд нь аль үйлдэл ямар төлөвт хүргэж байгааг ойлгомжтой харуулдаг ч бүх боломжит үйлдлийн дарааллыг хамарч чаддаггүй. Тиймээс дараагийн хэсэгт бүх богино дарааллыг үүсгэж, I1–I3 инвариантуудыг шалгасан. Ингэхэд энгийн шилжилтийн тестүүдэд баригдаагүй `hasCoin`-ийн алдаа илэрсэн. Алдааг эхлээд regression тестээр дахин гаргаж үзээд, дараа нь кодыг засаж, checker болон бүх тестийг ахин ажиллуулсан. Энэ хоёр арга өөр өөр зүйл шалгадаг учраас хоорондоо нөхөж ажилладаг гэж ойлгосон. TLA+ зэрэг model checking хэрэгслүүд энэ санааг илүү том төлөвийн орон зай, зэрэгцээ ажиллагаа, хугацааны шинж чанар болон илүү нарийн инвариантууд дээр хэрэгжүүлэхэд тусалдаг. Гэхдээ ямар ч bounded шалгалтын дүгнэлтийг сонгосон хязгаарын хүрээнд нь ойлгох хэрэгтэй.

## Ажиллуулалт ба нотолгоо

Бүх командын бодит гаралтыг `results/` хавтаст хадгалсан. Гол файлууд:

| Файл | Юуг харуулах вэ |
|---|---|
| `mvn-test-B.txt` | Алдаа суулгасан starter код дээрх шилжилтийн тестүүдийн үр дүн |
| `checker-bug.txt` | Алдаа илэрсэн үеийн 4095 шалгалт болон counterexample |
| `mvn-test-regression-red.txt` | Засварын өмнө regression тест унасны нотолгоо |
| `checker-clean.txt` | Засварын дараах checker-ийн 4095 шалгалт |
| `mvn-test-final.txt` | Засварын дараах бүх тестийн үр дүн |
| `mvn-test-clean-clone.txt` | Шинэ хавтас руу clone хийгээд дахин ажиллуулсан үр дүн |
| `java-version.txt`, `mvn-version.txt` | Ашигласан Java болон Maven хувилбар |

Дахин ажиллуулахдаа төслийн үндсэн хавтаснаас дараах командуудыг ашиглана:

```bash
mvn clean test
mvn -Dtest=ExplorerTest test
```

Git-ийн түүхэнд ажлын үе шатуудыг тус тусад нь commit хийсэн: Starter → B → C → D1 → D2. Эх кодын засвар зөвхөн D2 commit-д орсон. Цэвэр clone дээр `mvn clean test` ажиллуулахад мөн **18 тест амжилттай** болсон.
