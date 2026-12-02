public class MiniAdventureSimulator{

    public static void main(String[] args){
        King Arthur = new King();
        Arthur.Weapon();

        Queen Joana = new Queen();
        Joana.Weapon();

        Knight Pedro = new Knight();
        Pedro.Weapon();

        Troll Zurg = new Troll();
        Zurg.Weapon();

        Arthur.setWeapon(new Sword());
        Joana.setWeapon(new Knife());
        Pedro.setWeapon(new BowAndArrow());
        Zurg.setWeapon(new Axe());

        Arthur.Weapon();
        Joana.Weapon();
        Pedro.Weapon();
        Zurg.Weapon();
    }
}
