# GitHub Actions

Redeploy is designed for seamless integration with GitHub Actions.

## Example Workflow

Create a file at `.github/workflows/deploy.yml`:

```yaml
name: Deploy Application

on:
  push:
    branches: [ main ]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: Install Redeploy
        run: pip install redeploy

      - name: Setup Deployment (Quiet)
        run: |
          redeploy -q setup my-app \
            --path $GITHUB_WORKSPACE \
            --build "npm run build" \
            --deploy "scp -r dist/ user@vps:/var/www"

      - name: Deploy
        run: redeploy -q deploy my-app
```

## Benefits of using Redeploy in CI
- **Standardization**: Same commands locally and in CI.
- **Abstraction**: Script your build/deploy logic in the CLI rather than long YAML blocks.
- **Cross-platform**: Use the same tool if your runners switch to Windows or macOS.
