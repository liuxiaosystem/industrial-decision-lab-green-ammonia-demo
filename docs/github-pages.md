# GitHub Pages

The repository includes `.github/workflows/pages.yml`, which publishes only the `demo` directory.

After pushing the repository:

1. Open the GitHub repository settings.
2. Select **Pages**.
3. Set **Source** to **GitHub Actions**.
4. Run the `pages` workflow or push to the `main` branch.

The workflow does not build or upload private Python services. It publishes the static HTML, CSS, JavaScript, and three-port synthetic sample only.

