# Architectural Design Patterns

## MVC (Model-View-Controller):
- **Model:** Represents the data and business logic.
- **View:** Represents the UI components and display logic.
- **Controller:** Manages the communication between the model and the view, handling user input and updating the model and view accordingly.

## MVVM (Model-View-ViewModel):
- **Model:** Represents the data and business logic.
- **View:** Represents the UI components and display logic.
- **ViewModel:** Acts as an intermediary between the view and the model, handling the logic for the UI and providing data binding.

## MVT (Model-View-Template):
- **Model:** Represents the data and business logic.
- **View:** Usually handles the presentation logic and acts as a bridge between the model and the template.
- **Template:** Handles the HTML and rendering of the UI, often used in web frameworks like Django.

## MVP (Model-View-Presenter):
- **Model:** Manages the data and business logic.
- **View:** Displays the data and sends user actions to the Presenter.
- **Presenter:** Acts as an intermediary between Model and View, handling the user input, processing it, and updating the View.

## VIPER (View-Interactor-Presenter-Entity-Router):
- **View:** Displays what it is told to by the Presenter and relays user input back to the Presenter.
- **Interactor:** Contains the business logic as specified by a use case.
- **Presenter:** Contains the view logic for preparing content for display (as received from the Interactor) and for reacting to user inputs (by requesting new data from the Interactor).
- **Entity:** Contains basic model objects used by the Interactor.
- **Router:** Handles navigation logic.

## MVU (Model-View-Update):
- **Model:** Represents the state of the application.
- **View:** Renders the current state of the Model to the screen.
- **Update:** Takes messages (events) and the current state, returning a new state.

## PAC (Presentation-Abstraction-Control):
- **Presentation:** Manages the user interface.
- **Abstraction:** Contains the business logic and data.
- **Control:** Connects Presentation and Abstraction, mediating the flow of data and control.

## Flux:
- **Store:** Holds the application state and logic.
- **View:** Displays the state from the Store and emits actions based on user interactions.
- **Dispatcher:** Central hub for managing all actions and updates.
- **Action:** Payloads of information that send data from the application to the Dispatcher.

## Redux (a variant of Flux):
- **Store:** Holds the whole state tree of the application.
- **Action:** Describes the changes in the state.
- **Reducer:** Pure functions that take the current state and action and return a new state.

## Clean Architecture:
- **Entities:** Enterprise-wide business rules.
- **Use Cases:** Application-specific business rules.
- **Interface Adapters:** Convert and present data for the use cases and entities.
- **Frameworks and Drivers:** External agencies like databases and web frameworks.

## Hexagonal Architecture (Ports and Adapters):
- **Core (Hexagon):** Business logic, independent of external systems.
- **Ports:** Interfaces to the core logic.
- **Adapters:** Implementations of the interfaces to interact with external systems (e.g., UI, databases).




--------------------------------------------------------------------------
Layered (N-tier) Architecture:
Divides the application into layers (e.g., presentation, business logic, data access) to separate concerns and promote modularity.

Microservices Architecture:
Structures an application as a collection of loosely coupled, independently deployable services, each focusing on a specific business function.

Event-Driven Architecture:
Uses events to trigger and communicate between decoupled services or components, promoting responsiveness and scalability.

Serverless Architecture:
Relies on cloud services to execute functions in response to events, allowing developers to focus on code without managing servers.

Service-Oriented Architecture (SOA):
Builds software systems as a set of interoperable services that can be reused and orchestrated to perform complex tasks.

Client-Server Architecture:
Splits the system into client devices that request services and servers that provide services, commonly used in networked applications.

Peer-to-Peer (P2P) Architecture:
Distributes workload among peers (nodes) that share resources directly without a centralized server, often used in file sharing and decentralized systems.

Pipe and Filter Architecture:
Processes data through a series of independent components (filters) connected by channels (pipes), commonly used in data processing and compiler design.

Broker Architecture:
Uses a broker component to manage communication between clients and servers, enabling location transparency and scalability.

Hexagonal Architecture (Ports and Adapters):
Emphasizes separation between the core logic and external systems, using ports and adapters to interact with the outside world, enhancing testability and flexibility.

Clean Architecture:
Focuses on separating the software's core business logic from delivery mechanisms and frameworks, promoting independence and maintainability.

Model-Driven Architecture (MDA):
Uses models to define and generate application code, providing a high level of abstraction and automation.

