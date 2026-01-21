import argparse
import sys
from .banner import print_banner
from .core.setup import register_deployment
from .core.deploy import execute_pipeline, list_all, remove

def main():
    parser = argparse.ArgumentParser(
        prog="redeploy",
        description="Redeploy — Cross-platform, GitOps-ready deployment automation tool."
    )
    parser.add_argument("-q", "--quiet", action="store_true", help="Suppress banner and non-essential output.")
    parser.add_argument("-v", "--version", action="version", version="Redeploy 1.0.0")

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    setup_parser = subparsers.add_parser("setup", help="Register a new deployment.")
    setup_parser.add_argument("name", nargs="?", help="A unique name for the deployment.")
    setup_parser.add_argument("--path", help="Local directory path of the project.")
    setup_parser.add_argument("--git", help="Optional Git remote URL for cloning.")
    setup_parser.add_argument("--branch", default="main", help="Git branch to track (default: main).")
    setup_parser.add_argument("--build", help="Command to build the project.")
    setup_parser.add_argument("--deploy", help="Command to deploy the project.")
    setup_parser.add_argument("--provider", default="custom", help="Provider tag (e.g., netlify, surge, vercel).")

    deploy_parser = subparsers.add_parser("deploy", help="Run deployment pipeline.")
    deploy_parser.add_argument("name", help="Name of the deployment to run.")
    deploy_parser.add_argument("--skip-git", action="store_true", help="Skip git pull step.")
    deploy_parser.add_argument("--no-build", action="store_true", help="Skip build step.")
    deploy_parser.add_argument("--no-deploy", action="store_true", help="Skip deploy step.")

    subparsers.add_parser("list", help="List all registered deployments.")

    remove_parser = subparsers.add_parser("remove", help="Remove a deployment registration.")
    remove_parser.add_argument("name", help="Name of the deployment to remove.")

    args = parser.parse_args()

    if not args.quiet and args.command != "list":
        print_banner(animated=(args.command == "setup"))

    if args.command == "setup":
        register_deployment(args)
    elif args.command == "deploy":
        execute_pipeline(
            args.name, 
            skip_git=args.skip_git, 
            run_build=not args.no_build, 
            run_deploy=not args.no_deploy
        )
    elif args.command == "list":
        list_all()
    elif args.command == "remove":
        remove(args.name)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
