# Docker Lab Manual Report Part-2

**Due:** 2026-10-22 23:59

<div>

### Assignment: Docker Lab Manual Report Part-2

#### Objective

This assignment will guide you through performing all steps outlined in the Docker Lab Manual. You will install Docker, explore DockerHub, create and manage containers, and set up a full web application.

[Docker Lab Manual Part-2.pdf](../attachments/docker-lab-manual-part-2.pdf) · [Download](https://github.com/michae1lm/cybersecurity-wsu/raw/refs/heads/main/courses/CPTS-322/materials/attachments/docker-lab-manual-part-2.pdf)

Web Application Code: techworld-js-docker-demo-app.zip

------------------------------------------------------------------------

### Part 2: Required Lab Exercises

#### Instructions

1.  **Perform Each Step in the Lab Manual**

    - Complete **Lab 4**, **Lab 5**, and **Lab 6** as specified in the Docker Lab Manual - Part 2.
    - Ensure you execute each command as instructed and understand its purpose before moving forward.
    - Use the descriptions and commands in the lab manual to help guide you through each task.

2.  **Take Screenshots for Each Step**

    - For each command or action, take a screenshot showing the output in your terminal or browser (where applicable).
    - Ensure that the screenshots are clear, labeled, and can be easily matched with each corresponding step in your report.

3.  **Prepare Your Report**

    - **Title Page**: Include your name, course, and assignment title.

    - **Lab 4: Automating with Docker Compose**

      - Describe each step in the lab, including creating the `mongo.yaml` file and running Docker Compose.
      - Take screenshots of running `docker-compose -f mongo.yaml up` to set up MongoDB and Mongo Express, accessing Mongo Express in your browser, and starting the Node.js application.
      - Document the process of stopping containers with `docker-compose -f mongo.yaml down` and verify network removal with `docker network ls`.

    - **Lab 5: Creating Docker Images**

      - Follow the steps to create a Dockerfile and build a Docker image using `docker build`.
      - Include screenshots of your Dockerfile, the build command output, and verifying the image creation with `docker images`.

    - **Lab 6: Uploading Images to Docker Hub**

      - Document the steps for logging into Docker Hub, tagging your image, and pushing it to your Docker Hub repository.
      - Take screenshots of each command's output (login, tagging, pushing) and verify the image upload by checking Docker Hub.

4.  **Create a PDF Document**

    - Compile your report with each section clearly labeled and organized.
    - Each screenshot should be accompanied by a description of the action performed and the expected outcome.
    - Format the report to be easy to read, with clear headings for each lab section and sub-section.

5.  **Upload the PDF Report**

    - Save the report as a PDF and upload it as per the submission instructions.

### Extra Credit Score: Creating and Uploading a Custom Docker Image (3 Points)

For extra credit, create a custom Docker image based on a simple program of your choice (e.g., a "Hello World" script or basic calculator). This task reinforces the concepts learned in **Part 1** and **Part 2**.

#### Steps:

1.  **Write a Simple Program**

    - Create a basic script in any language (e.g., Python, JavaScript) that performs a simple task.

2.  **Create a Dockerfile**

    - Write a Dockerfile to containerize your program. Include necessary commands to copy your script and define its execution environment.

3.  **Build the Docker Image**

    - Use `docker build` to create an image of your program, and tag it with a unique name.

4.  **Push the Image to Docker Hub**

    - Log in to Docker Hub, tag your image, and push it to your Docker Hub repository.

5.  **Document the Process**

    - In your report, add an **Extra Credit** section describing each step, including Dockerfile creation, building the image, tagging, and pushing. Attach screenshots of each key step and a link to your Docker Hub repository showing the uploaded image.

</div>

> One original attachment has no verified public copy in this archive.
