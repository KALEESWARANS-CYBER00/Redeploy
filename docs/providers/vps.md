# VPS Deployment

Deploying to a Virtual Private Server (VPS) is straightforward with Redeploy.

## Configuration Example

```bash
redeploy setup my-vps \
  --path ./my-app \
  --build "npm run build" \
  --deploy "rsync -avz dist/ user@1.2.3.4:/var/www/my-app"
```

## Tips for VPS
- **SSH Keys**: Ensure your SSH keys are configured so `rsync` or `scp` don't prompt for passwords during common deployment runs.
- **Environment Variables**: Use the `--deploy` command to trigger remote restarts if needed, e.g., `"ssh user@1.2.3.4 'sudo systemctl restart nginx'"`
