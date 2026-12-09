package mn.edu.must.sqat;

import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;

class GumballMachineTest {
    @Test void initialPositiveGumballsStartsIdle() {
        GumballMachine m = new GumballMachine(3);
        assertAll(() -> assertEquals(GumballMachine.State.IDLE,m.getState()),
                () -> assertEquals(3,m.getGumballs()), () -> assertFalse(m.hasCoin()));
    }
    @Test void initialZeroGumballsStartsSoldOut() {
        GumballMachine m = new GumballMachine(0);
        assertEquals(GumballMachine.State.SOLD_OUT,m.getState());
    }
    @Test void idleInsertCoinMovesToReady() {
        GumballMachine m=new GumballMachine(2);
        assertTrue(m.insertCoin());
        assertEquals(GumballMachine.State.READY,m.getState());
        assertTrue(m.hasCoin());
    }
    @Test void idleEjectCoinIsIgnored() {
        GumballMachine m=new GumballMachine(2);
        assertFalse(m.ejectCoin());
        assertEquals(GumballMachine.State.IDLE,m.getState());
        assertFalse(m.hasCoin());
    }
    @Test void idleTurnCrankIsIgnored() {
        GumballMachine m=new GumballMachine(2);
        assertFalse(m.turnCrank());
        assertEquals(2,m.getGumballs());
        assertEquals(0,m.getDispensed());
    }
    @Test void idleRefillAddsGumballs() {
        GumballMachine m=new GumballMachine(2);
        assertTrue(m.refill(3));
        assertEquals(5,m.getGumballs());
        assertEquals(GumballMachine.State.IDLE,m.getState());
    }
    @Test void readyInsertCoinIsIgnored() {
        GumballMachine m=new GumballMachine(2); m.insertCoin();
        assertFalse(m.insertCoin());
        assertEquals(GumballMachine.State.READY,m.getState());
        assertTrue(m.hasCoin());
    }
    @Test void readyEjectCoinReturnsToIdle() {
        GumballMachine m=new GumballMachine(2); m.insertCoin();
        assertTrue(m.ejectCoin());
        assertEquals(GumballMachine.State.IDLE,m.getState());
        assertFalse(m.hasCoin());
    }
    @Test void readyTurnCrankWithMoreThanOneGumballReturnsToIdle() {
        GumballMachine m=new GumballMachine(2); m.insertCoin();
        assertTrue(m.turnCrank());
        assertEquals(GumballMachine.State.IDLE,m.getState());
        assertEquals(1,m.getGumballs());
        assertEquals(1,m.getDispensed());
        // Энэ тестэд шилжилтийн үр дүнг шалгаж, I1-I3 инвариантуудыг checker хэсэгт тусад нь шалгасан.
    }
    @Test void readyTurnCrankWithLastGumballMovesToSoldOut() {
        GumballMachine m=new GumballMachine(1); m.insertCoin();
        assertTrue(m.turnCrank());
        assertEquals(GumballMachine.State.SOLD_OUT,m.getState());
        assertEquals(0,m.getGumballs());
        assertEquals(1,m.getDispensed());
    }
    @Test void readyRefillAddsGumballsAndKeepsReady() {
        GumballMachine m=new GumballMachine(2); m.insertCoin();
        assertTrue(m.refill(2));
        assertEquals(4,m.getGumballs());
        assertEquals(GumballMachine.State.READY,m.getState());
        assertTrue(m.hasCoin());
    }
    @Test void soldOutInsertCoinIsReturned() {
        GumballMachine m=new GumballMachine(0);
        assertFalse(m.insertCoin());
        assertEquals(GumballMachine.State.SOLD_OUT,m.getState());
        assertFalse(m.hasCoin());
    }
    @Test void soldOutEjectCoinIsIgnored() {
        GumballMachine m=new GumballMachine(0);
        assertFalse(m.ejectCoin());
        assertEquals(GumballMachine.State.SOLD_OUT,m.getState());
    }
    @Test void soldOutTurnCrankIsIgnored() {
        GumballMachine m=new GumballMachine(0);
        assertFalse(m.turnCrank());
        assertEquals(0,m.getGumballs());
        assertEquals(0,m.getDispensed());
    }
    @Test void soldOutRefillReturnsToIdle() {
        GumballMachine m=new GumballMachine(0);
        assertTrue(m.refill(2));
        assertEquals(2,m.getGumballs());
        assertEquals(GumballMachine.State.IDLE,m.getState());
    }
    @Test void nonPositiveRefillIsIgnored() {
        GumballMachine m=new GumballMachine(2);
        assertFalse(m.refill(0));
        assertFalse(m.refill(-1));
        assertEquals(2,m.getGumballs());
        assertEquals(GumballMachine.State.IDLE,m.getState());
    }

    @Test void regression_insertCoinThenCrankClearsCoin() {
        GumballMachine m=new GumballMachine(1);
        assertTrue(m.insertCoin());
        assertTrue(m.turnCrank());
        assertFalse(m.hasCoin(), "Зоос бохь гаргахад зарцуулагдсан байх ёстой");
        assertEquals(GumballMachine.State.SOLD_OUT,m.getState());
    }

}
