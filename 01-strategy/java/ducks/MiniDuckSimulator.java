public class MiniDuckSimulator {
    public static void main(String[] args) {
        MallardDuck fofo = new MallardDuck();
        fofo.performQuack();
        
        RubberDuck Bob = new RubberDuck();
        Bob.performQuack();
        Bob.performFly();

        ModelDuck Rocky = new ModelDuck();

        Rocky.performFly();
        Rocky.setFlyBehavior(new FlyRocketPowered());
        Rocky.performFly();
    }
}
