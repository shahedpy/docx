# OOP
## Classes & Objects
- Classes are blueprint for objects. They define the properties and behaviours that objects of the class will have.
- Objects are instance of classes. They represent real-world entities and have states and behaviours.

```java
class Car {
  String brand;
  int year;

  void start(){
    // statements
  }
}

Car myCar = new Car();
myCar.brand = "Toyota";
myCar.year = 2022;
myCar.start();
```

## Inheritence
- Inheritence allows a class (sub class/derived class) to inherit properties and behaviors from another class (super class/base class).
- It promotes code reusability and establishes an "is-a" relationship.

```java
class Animal {
  void eat(){
    System.out.println("Animal is eating...");
  }
}

class Dog extends Animal {
  void bark(){
    System.out.println("Dog is barking...");
  }
}

Dog myDog = new Dog();
myDog.eat();
myDog.bark();

```


## 



