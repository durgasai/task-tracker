# Task Tracker

A simple task tracker with a CRUD REST API and browser UI.

## API Endpoints

### Get all tasks
```bash
curl -X GET http://localhost:5000/tasks
```

### Get a task by ID
```bash
curl -X GET http://localhost:5000/tasks/{id}
```

### Create a task
```bash
curl -X POST http://localhost:5000/tasks -H 'Content-Type: application/json' -d '{"title": "New Task", "completed": false}'
```

### Update a task
```bash
curl -X PUT http://localhost:5000/tasks/{id} -H 'Content-Type: application/json' -d '{"completed": true}'
```

### Delete a task
```bash
curl -X DELETE http://localhost:5000/tasks/{id}
```

## Running the Application

1. Build the Docker image:
   ```bash
   docker build -t task-tracker .
   ```
2. Run the Docker container:
   ```bash
   docker run -p 5000:5000 task-tracker
   ```

Access the app at `http://localhost:5000`.

## Accessing the application

After deployment, open the local URL printed in the GitHub Actions run summary
(for example, `http://localhost:8081`). The application is exposed by a
Kubernetes NodePort Service on port 30080; the workflow reports the host port
mapped by Kind. This URL targets the Mac running Kind, not a public internet
endpoint. Other devices on the LAN can reach it only if the host binding and
firewall allow access.

## PersonalAgent local Kind cluster

Create this dedicated cluster once before its first deployment. It uses a separate kubeconfig and leaves the current kubectl context unchanged:

```bash
mkdir -p "$HOME/.kube/personalagent"
kind create cluster --name pa-durgasai-task-tracker-9cf058 --config personalagent-kind-config.yaml --kubeconfig "$HOME/.kube/personalagent/pa-durgasai-task-tracker-9cf058-config"
```

The application URL on the Kind host is `http://localhost:8081`. The workflow selects this cluster explicitly using its dedicated kubeconfig.
