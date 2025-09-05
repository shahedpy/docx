# Android
## Components of Android Application
### 1. Activities
### 2. Services
#### Introduction to Services
Service can be described as long running background app without any user interface (UI). The services will be running as a separate thread, while any other activity and task is running on foreground. It can be managed by app component such as activity. While developing android app, we should be able to manage different task simultaneously. For example, playing music in background while playing games. Such simultaneous tasks are managed by services. To interact with services we need to create an activity. For example, service might interact with a content provider, music player and so on. All these tasks will be running in the background.

#### Forms of Services
Services are used for regularly updating the data source in background. The updated data source is used by activities running on foreground. Services are mainly used for triggering notifications such as email or message arrival. Services are controlled (i.e. Started/stopped) from other android app components such as broadcast receivers, activities and other service components. Services are classified into two types. They are

- Unbound Services
- Bound Services

### 3. Broadcast Receivers
### 4. Content Providers


Switch JAVA
```shell
sudo update-alternatives --config java
```

## Integrations
- [Firebase Realtime Database](firebase_realtime_database.md)
