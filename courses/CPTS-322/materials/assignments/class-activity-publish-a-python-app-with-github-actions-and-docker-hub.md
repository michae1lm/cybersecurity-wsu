# Class Activity \| Publish a Python App with GitHub Actions and Docker Hub

**Due:** 2026-11-10 23:59

<div>

Follow **Steps of the Python CI/CD Lab Manual** to test a Flask application, publish its Docker image through GitHub Actions, and verify that the published image runs on your computer.

[Python_CI_CD_Docker_Lab_Manual-2.pdf](../attachments/python-ci-cd-docker-lab-manual-2.pdf) · [Download](https://github.com/michae1lm/cybersecurity-wsu/raw/refs/heads/main/courses/CPTS-322/materials/attachments/python-ci-cd-docker-lab-manual-2.pdf)

## What to do

1.  **Set up your repository.** Recreate the files and folders shown in the lab manual in your own GitHub repository.

2.  **Configure Docker Hub and GitHub Actions.** Create your Docker Hub repository and add `DOCKERHUB_USERNAME` and `DOCKERHUB_TOKEN` as GitHub Actions repository secrets. Keep the token out of your code and screenshots.

3.  **Run the pipeline.** Push your lab files to `main`. In the **Actions** tab, confirm that both the **build** and **deploy** jobs pass.

4.  **Verify the published image.** Confirm that the `latest` tag appears on Docker Hub. Pull the image from Docker Hub, run it as a container, and open the app in your browser. The page should display **`App is running! 3 + 2 = 5`**.

## What to submit

Submit **one PDF and your GitHub repository link** in Canvas. Put your screenshots in lab order. Include evidence of:

- Your repository structure, including the test and workflow files

- The successful **build** and **deploy** jobs

- The **`latest`** tag on Docker Hub

- The expected browser response while the container is running from the published image

</div>
