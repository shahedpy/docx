# Angular

## Introduction

### What is angular?

Angular is a TypeScript-based front-end framework for building scalable, maintainable, and dynamic web applications.

### Framework vs libraries

| Framework                                       | Library                                    |
| ----------------------------------------------- | ------------------------------------------ |
| Complete solution with structure and tools      | Focuses on specific tasks or functionality |
| Opinionated (defines how you should build apps) | Flexible and used within frameworks        |
| Example: Angular                                | Example: React, jQuery                     |

### Key Features of Angular

- Two-way data binding
- Dependency Injection
- Modular architecture
- TypeScript-based
- CLI (Command Line Interface) support
- Directives and components
- Routing and navigation

## Installation & Setup

### Check Angular Installation

```bash
ng --version
```

## Install Angular CLI Globally

```bash
sudo npm install -g @angular/cli
```

## Create a New Angular Project and Run

```bash
ng new <project_name>
# or
ng new <project_name> --style scss
cd <project_name>
ng serve

# open in browser automatically
ng serve --open

# custom port
ng serve --host 0.0.0.0 --port 8080 --open
```

## Update & Integrations

### Update Angular Core & CLI

```bash
ng update @angular/core @angular/cli
```

### Add Firebase (AngularFire)

```bash
ng add @angular/fire
```

### Add PWA Support

```bash
ng add @angular/pwa
```

## Modules & Components

## Generate a Module (with Routing)

```angular
ng generate module student --routing
# or
ng g m student --routing
```

## Generate a Component

```bash
ng generate component <component_name>
# or
ng g c <component_name>
```
With inline template:
```
ng g c <header> --inline-template
```
Within a specific module:
```
ng g c student/create --module=student
```
## Services

### Generate a Service

```bash
ng generate service <service_name>
# or
ng g s services/auth
```

## Testing

```bash
ng test
```
## Styling

### Install Bootstrap & Bootstrap Icons

```
npm install bootstrap bootstrap-icons
```

## Template Tips

### Conditional Rendering

```html
<div *ngIf="condition">Content to display</div>
```

## Code Cleanup

## Remove Unused Imports

```bash
ng generate @angular/core:cleanup-unused-imports
```

## Build & Deploy

### Build the Application
```
ng build
```
