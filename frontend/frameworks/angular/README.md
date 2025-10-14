# Angular

## Introduction

### What is angular?

Angular is a TypeScript-based front-end framework for building scalable, maintainable, and dynamic web applications.

- Framework vs libraries
- Features of angular


## Check angular installation

```bash
ng --version
```
## Install angular globally
```
sudo npm install -g @angular/cli
```
## Start new project
```
ng new <project_name>
```
## Run angular app
```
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

