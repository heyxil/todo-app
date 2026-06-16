# A simple TODO list application

This is a simple application for maintaining your TODO list. You can add tasks, mark them completed, or delete them.

## Running the app in a container

```console
docker build -t todo-app .
docker run -p 8000:8000 todo-app
```

Then access the app in your browser at http://127.0.0.1:8000

You could also use e.g. a bind mount to store the TODO task data on the host filesystem:

```console
docker run -v ./todo-data:/app/data -p 8000:8000 todo-app
```
