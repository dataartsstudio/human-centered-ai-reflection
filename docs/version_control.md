# Version Control and Traceability

Git records local project history through commits, while GitHub will host the shared remote repository. The repository uses a two-branch workflow:

- `main`: reviewed milestone snapshots suitable for submission or demonstration
- `development`: active requirements, design, code, test, and documentation work

Each commit describes one coherent change. Design changes must update the related requirements and documentation in the same branch. A non-fast-forward merge preserves a visible milestone boundary when `development` is integrated into `main`.

## Remote publication commands

After creating an empty GitHub repository, run:

```bash
git remote add origin INSERT_GITHUB_URL
git push -u origin main
git push -u origin development
```

The final assignment document must replace its repository placeholder with the resulting read-only URL.
