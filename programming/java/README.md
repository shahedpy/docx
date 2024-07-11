# Java
## OOP
### Classes & Objects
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

### Inheritence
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


### Polymorphism
- Polymorphism allows object of different classes to be treated as objects of a common superclass.
- It can be achieved through method overriding (runtime polymorphism) and method overloading (compile-time polymorphism).

```java
class Animanl{
  void makeSound(){
    System.out.println("Animal is making a sound...");
  }
}
class Dog extends Animal {
  @Override
  void makeSound(){
    System.out.println("Dog is barking...");
  }
}
Animal myAnimal = new Dog();
myAnimal.makeSound();
```

### Encapsulation
- Encapsulation is the bundling of data (attributes) and methods that operate on the data into a single unit (class).
- It restricts direct access to data and mandates access through methods (getters and setters).

```java
class Student {
  private String name;
  private int age;

  public String getName(){
    return name;
  }

  public String setName(){
    this.name = name;
  }
}

```


### Abstraction
- Abstraction focuses on hiding the implementation details and showing only the essential features of an object.
- Abstract classes and interfaces are used to achieve abstraction.

```java
abstract class Shape {
  abstract void draw();
}
class Circle extends Shape {
  void draw(){
    System.out.println("Drawing a circle...");
  }
  
}
```

### Constructors
- Contstructors are special methods used to initialize objects. They have the same name as the class and no return type.
- They are called automatically when an object is created.

```java
class Car {
  String brand;

  public Car(String brand){
    this.brand = brand;
  }
}

Car myCar = new Car("Toyota");
```

### Overloading and overriding
- Overloading occurs when a class has multiple methods with the same name but different parameters.
- Overriding occurs when a subclass provides a specific implementation for a method that is already defined in its superclass.

```java
class MathOperations {
  int add(int a, int b){
    return a + b;
  }
  double add(double a, double b){
    return a + b;
  }
}
```
