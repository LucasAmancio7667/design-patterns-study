# Strategy

> Define a family of algorithms, encapsulate each one, and make them
> interchangeable.

## Pain

In the duck simulator, `Duck` was a superclass with behaviors that varied
between subclasses (flying, quacking). With plain inheritance:

- a rubber duck inherited `fly()` and ended up flying;
- every subclass that behaved differently had to override methods one by one;
- a change in the superclass rippled to every subclass, including the ones
  that should not be affected.

## Solution

Each behavior that varies becomes its own family of classes behind an
interface: `FlyBehavior` (`FlyWithWings`, `FlyNoWay`) and `QuackBehavior`
(`Quack`, `Squeak`, `MuteQuack`).

`Duck` no longer implements these behaviors. It **holds** a behavior object
(composition) and **delegates** to it:

```
Duck
 ├─ flyBehavior   : FlyBehavior     (fly_behavior in Python)
 ├─ quackBehavior : QuackBehavior   (quack_behavior in Python)
 ├─ performFly()    → flyBehavior.fly()
 └─ performQuack()  → quackBehavior.quack()
```

Each concrete duck picks its behaviors in the constructor, and a setter can
swap them at runtime. Adding a new behavior means adding a new class: the
`Duck` superclass does not change (Open/Closed principle, the "O" in SOLID).

## When to use

- A behavior varies between classes (flying, quacking, a weapon).
- Behaviors need to be swapped at runtime.
- New behaviors should be added without touching the class that uses them.

## When NOT to use

- There are few variations and no expected growth: plain inheritance or an
  `if` is simpler.
- The behavior is the same for every class: encapsulating it only adds
  classes and indirection.

## Examples

| Folder | What it shows |
|---|---|
| `java/ducks` | the duck simulator |
| `java/mini_rpg` | characters and weapons, swapped at runtime |
| `python` | the duck simulator translated to Python |

## How to run

From the repository root:

### Requirements
- A JDK (any LTS version)
- Python 3

### Java: duck simulator
```bash
cd 01-strategy/java/ducks
javac *.java
java MiniDuckSimulator
```

### Java: mini RPG
```bash
cd 01-strategy/java/mini_rpg
javac *.java
java MiniAdventureSimulator
```

### Python
```bash
cd 01-strategy/python
python duck_simulator.py
```