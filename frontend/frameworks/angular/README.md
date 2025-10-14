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
cd <project_name>
ng serve --open
```

## Generate module
```angular
ng generate module student --routing
```
or
```
ng g m student --routing
```

## Generate component
```bash
ng generate component Home

```
```
# ng g c home
```
or
```
ng generate component Header --inline-template
```
or
```
ng g c student/create --module=student
```


## Generate service
```
ng generate service services/RESTAPIService
```
or
```
ng g s services/auth
```

## Test
```
ng test
```

## How to install bootstrap
```
npm install bootstrap bootstrap-icons
```

## if in template

```html
<div *ngIf="condition">Content to display</div>
```
## Remove unused imports

```bash
ng generate @angular/core:cleanup-unused-imports
```

## Build

```
ng build
```

## custom host/port

```
ng serve --host 0.0.0.0 --port 8080 --open
```

```bash
ng update @angular/core @angular/cli
```

```bash
ng add @angular/fire
```

