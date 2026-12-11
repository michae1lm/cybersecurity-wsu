# Understanding Docker, Containers, Images, and Docker Hub

**Due:** 2026-10-16 23:59

<div>

**Class Activity: Understanding Docker, Containers, Images, and Docker Hub**

**Time: 20 minutes**

Read the blog below, then answer multiple-choice questions and short-answer questions.

### Blog: Why Docker Makes Software Easier to Share and Run

**The problem: “It works on my computer!”**

Imagine your team is developing a campus event application using Python. It works correctly on your laptop. However, when a teammate downloads the source code, the application fails.

Why? Your laptop has Python 3.12, but your teammate uses a different version. You installed a required library that your teammate does not have. Your application also expects certain configuration settings.

The same problem can occur when you move the application to a testing or production server. **Sharing source code does not automatically share the environment needed to run it.**

Manually installing dependencies on every computer takes time and can introduce mistakes. Teams need a repeatable way to package and run their applications.

**What is Docker, and why do we need it?**

Docker is a platform for building, sharing, and running applications in **containers**. It helps developers package an application with the runtime, libraries, and other dependencies it needs.

For the campus event application, the package could include the application code, a particular Python version, and the required Python libraries.

Docker helps teams:

- **Reduce environment differences:** Developers and testers can work with the same packaged application environment.
- **Simplify setup:** New team members can use a prepared image instead of installing every dependency manually.
- **Avoid dependency conflicts:** Applications that need different library versions can run in separate containers.
- **Support testing and deployment:** Teams can test a packaged image and use that same image when deploying the application.

Docker does not automatically fix programming errors or missing configuration. Applications still require compatible platforms, correct settings, and testing.

**What is a container?**

A **container** is an isolated environment in which an application runs. It provides the application with its own view of files, processes, and networking.

For example, your campus event application could run in one container while a database runs in another. Each container has its own role, and the containers can communicate through configured networks.

Containers share the operating system kernel of their container host. Unlike a traditional virtual machine, each container does not need its own complete guest operating system. This generally makes containers smaller and faster to start than virtual machines.

When Docker Desktop runs Linux containers on Windows or macOS, it commonly uses a Linux virtual machine to provide the required Linux kernel.

**What is a Docker image?**

A **Docker image** is a read-only package used to create containers. It contains application files, runtime components, libraries, and configuration defaults.

Think of an image as a **class** and a container as an **object created from that class**. The image defines the packaged environment; each container is a separate instance.

For example, an image called `campus-events:1.0` could contain:

- The campus event application code.
- The Python runtime.
- Required Python libraries.
- A default command for starting the application.

You can create several containers from this single image. Each container has its own writable layer. Changing a file in one container does not automatically change the image or another container.

Also, an image is not a running application. A container must be created and started to execute the application.

**How is an image created?**

Developers commonly create images using a **Dockerfile**. A Dockerfile is a text file containing instructions for building an image.

For the campus event application, these instructions might specify:

1.  Start with an image containing Python.
2.  Copy the application files into the image.
3.  Install the required libraries.
4.  Specify the default command to start the application.

Keep these three concepts separate:

<div>

<div>

<div>

| Concept        | Purpose                                                                             |
|----------------|-------------------------------------------------------------------------------------|
| **Dockerfile** | Gives instructions for building an image.                                           |
| **Image**      | Packages the application and its environment.                                       |
| **Container**  | Is an instance created from an image; when started, it runs the configured process. |

</div>

</div>

</div>

**What is Docker Hub?**

**Docker Hub** is an online registry where individuals and organizations store, find, and share Docker images.

A registry contains **repositories**, and a repository can contain multiple versions of an image identified by **tags**. For example, `campus-events:1.0` uses `1.0` as its tag. Tags are useful labels, but they can be reassigned to different image content.

Docker Hub also provides existing images for software such as Python, Nginx, and PostgreSQL. Developers can use suitable existing images as starting points.

Two important actions are:

- **Push:** Upload an image to a registry.
- **Pull:** Download an image from a registry.

Docker Hub stores and distributes images. **Uploading an image to Docker Hub does not mean the application is running there.** Someone must use that image to create and start a container on a suitable machine.

**Putting everything together**

Your team writes a Dockerfile and builds an image of the campus event application. You push the image to Docker Hub. A teammate pulls the image and starts a container from it.

The teammate can now use the packaged runtime and dependencies without manually recreating your development environment.

The relationship is:

**Dockerfile → Build an image → Push to Docker Hub → Pull the image → Create and start a container**

### Part A: Multiple-Choice Questions

**Choose one correct answer for each question.**

**1. An application works on one student’s laptop but fails on another because of different library versions. How can Docker help?**

A. It automatically corrects errors in the source code.  
B. It packages the application with its runtime and dependencies.  
C. It eliminates the need for application testing.  
D. It replaces every computer’s operating system.

**2. Which statement correctly describes an image and a container?**

A. An image is a running application, while a container is its source code.  
B. An image and a container are two names for the same thing.  
C. An image is a reusable package, while a container is an instance created from it.  
D. A container is a set of instructions for building an image.

**3. What is the purpose of a Dockerfile?**

A. To provide instructions for building an image.  
B. To store all images available on Docker Hub.  
C. To preserve database data after a container is removed.  
D. To run every application without dependencies.

**4. Your team pushes an application image to Docker Hub. What has happened?**

A. The application has automatically started running on Docker Hub.  
B. Every teammate’s running container has automatically been updated.  
C. The application no longer needs a runtime.  
D. The image has been uploaded so others with access can pull it.

### Part B: Short-Answer Questions

**Answer each question in 1–2 sentences.**

**1.** Why might sharing source code alone be insufficient to run an application on a teammate’s computer? Explain how Docker helps.

**2.** Using the campus event application as an example, distinguish between a **Dockerfile**, an **image**, and a **container**.

</div>
