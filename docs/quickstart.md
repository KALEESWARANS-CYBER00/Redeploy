# Quickstart

Get your first project deployed with Redeploy in minutes.

## 1. Initialize a Project
Run the setup command to register your project:

```bash
redeploy setup my-project --path ./my-app --build "npm run build" --deploy "vercel --prod"
```

## 2. Deploy
Run the deployment pipeline:

```bash
redeploy deploy my-project
```

## 3. Use Interactive Mode
If you don't remember the flags, just run:

```bash
redeploy setup
```
Redeploy will walk you through the configuration step-by-step.
