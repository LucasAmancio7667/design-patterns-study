public abstract class Characters {
    
    WeaponsBehavior weaponsBehavior;
    public Characters(){

    }

    public abstract void display();

    public void Weapon(){
        weaponsBehavior.useWeapon();
    }

    public void setWeapon(WeaponsBehavior wb){
        weaponsBehavior = wb;
    }

}
