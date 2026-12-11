# Building and Deploying Your Software Engineering Project’s Web Application

**Due:** 2026-11-20 23:59

<div>

**Note: This is team assignment**

Complete this assignment using **the Software Engineering project your team is already developing this semester**. Work in your team’s existing GitHub repository and deploy the current version of your project’s web application.

### Assignment requirements

1.  **Containerize your application.** Add or update the `Dockerfile` in your project repository. Verify that the image builds and the application starts inside the container.

2.  **Build and publish the image with GitHub Actions.** Create a workflow in `.github/workflows/` that runs when changes are pushed to your main branch. The workflow must build the Docker image, tag it, and push it to Docker Hub.

3.  **Deploy the published image.** Deploy your web application to **Railway or a similar cloud platform** using either **your team’s GitHub repository** or **the Docker image your workflow published to Docker Hub**. Open the public URL to verify that the application loads, then test at least one core feature to confirm it works.

### Submission

Upload **one PDF** to Canvas. Include your team name, project name, and team members’ names at the top. Label each section and include the following.

|                                    |                                                                                                                                                                                                                                   |
|------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Required evidence                  | What to include in the PDF                                                                                                                                                                                                        |
| **GitHub repository and workflow** | A clickable link to your existing project repository and the path to your workflow YAML file.                                                                                                                                     |
| **Dockerfile**                     | The complete `Dockerfile` as readable code or a clear screenshot.                                                                                                                                                                 |
| **GitHub Actions run**             | Screenshot(s) showing the workflow name, the successful run status, and the completed build and push steps.                                                                                                                       |
| **Docker Hub image**               | A screenshot showing the image tag published by the workflow and a clickable link to the Docker Hub repository.                                                                                                                   |
| **Live deployment**                | A clickable public URL, a screenshot of the running application with the URL visible in the browser address bar, and a screenshot of the cloud deployment settings. Briefly state which feature you tested and what you observed. |

Before submitting, open the public URL in a private browser window to confirm it is reachable. Check that your links work, your screenshots are readable, and your PDF contains no passwords or access tokens.

### Grading rubric

|                             |        |                                                                                                                                                                                                            |
|-----------------------------|--------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Criterion                   | Marks  | How marks are awarded                                                                                                                                                                                      |
| **Dockerfile**              | 2      | **1** for a Dockerfile that builds the project image and **1** for starting the web application successfully in the container.                                                                             |
| **GitHub Actions workflow** | 3      | **1** for triggering the workflow on a push to the main branch, **1** for a successful image build, and **1** for authenticating through GitHub Actions secrets and successfully pushing the tagged image. |
| **Docker Hub publication**  | 2      | **1** for a working Docker Hub repository link and **1** for a screenshot showing the image tag published by the workflow.                                                                                 |
| **Cloud deployment**        | 2      | **1** for evidence that the platform deployed the same Docker Hub image and tag, and **1** for a working public URL where the application loads and a core feature can be verified.                        |
| **PDF submission**          | 1      | **1** for a single, clearly labeled PDF with team and project details, readable screenshots, and the GitHub repository link and workflow path.                                                             |
| **Total**                   | **10** |                                                                                                                                                                                                            |

</div>
