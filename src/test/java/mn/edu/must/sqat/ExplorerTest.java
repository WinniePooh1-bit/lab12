package mn.edu.must.sqat;

import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;

class ExplorerTest {
    private enum Event { INSERT, EJECT, CRANK, REFILL }
    private record Violation(int initial, String sequence, String invariant) {}

    @Test void boundedSearchFindsSeededInvariantViolation() {
        long checked=0;
        long violations=0;
        Violation shortest=null;
        for (int depth=0; depth<=5; depth++) {
            int sequenceCount=(int)Math.pow(4,depth);
            for (int initial : new int[]{0,1,3}) {
                for (int encoded=0; encoded<sequenceCount; encoded++) {
                    GumballMachine m=new GumballMachine(initial);
                    int value=encoded;
                    StringBuilder sequence=new StringBuilder();
                    for(int i=0;i<depth;i++) {
                        Event event=Event.values()[value%4]; value/=4;
                        if(i>0) sequence.append(" -> ");
                        sequence.append(eventName(event));
                        apply(m,event);
                    }
                    checked++;
                    String failed=violated(m);
                    if(failed!=null) {
                        violations++;
                        if(shortest==null) shortest=new Violation(initial,sequence.toString(),failed);
                    }
                }
            }
        }
        System.out.printf("Checked executions: %d%nInvariant-violating executions: %d%n",checked,violations);
        if(shortest!=null) System.out.printf("Shortest counterexample: initial=%d; sequence=%s; invariant=%s%n",
                shortest.initial(),shortest.sequence(),shortest.invariant());
        assertEquals(4095,checked,"Гүн 0-5, 3 эхлэлтэй бүх дарааллыг шалгах ёстой");
        assertEquals(0,violations,"Шалгасан бүх дараалалд I1-I3 инвариантууд хадгалагдах ёстой");
    }

    private static void apply(GumballMachine m, Event e) {
        switch(e) {
            case INSERT -> m.insertCoin();
            case EJECT -> m.ejectCoin();
            case CRANK -> m.turnCrank();
            case REFILL -> m.refill(2);
        }
    }
    private static String eventName(Event e) {
        return switch(e) { case INSERT -> "insertCoin"; case EJECT -> "ejectCoin";
            case CRANK -> "turnCrank"; case REFILL -> "refill(2)"; };
    }
    private static String violated(GumballMachine m) {
        if(m.getGumballs()<0) return "I1";
        if((m.getState()==GumballMachine.State.SOLD_OUT)!=(m.getGumballs()==0)) return "I2";
        if(m.hasCoin()!=(m.getState()==GumballMachine.State.READY)) return "I3";
        return null;
    }
}
