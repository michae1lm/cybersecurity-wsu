# Using GCC with MinGW

https://code.visualstudio.com/docs/cpp/config-mingw

# Using GCC with MinGW

In this tutorial, you configure Visual Studio Code to use the GCC C++ compiler (g++) and GDB debugger from mingw-w64 to create programs that run on Windows. After configuring VS Code, you will compile, run, and debug a simple Hello World program.

This tutorial does not teach you about GCC, GDB, minGW-w64, or the C++ language. For those subjects, there are many good resources available on the Web.

If you have any problems, feel free to file an issue for this tutorial in the VS Code documentation repository.

## Prerequisites

To successfully complete this tutorial, you must do the following steps:

1.  Install Visual Studio Code.

2.  Install the C/C++ extension for VS Code. You can install the C/C++ extension by searching for 'C++' in the Extensions view (Ctrl+Shift+X).

## Installing the MinGW-w64 toolchain

Get the latest version of MinGW-w64 via MSYS2, which provides up-to-date native builds of GCC, MinGW-w64, and other helpful C++ tools and libraries. This will provide you with the necessary tools to compile your code, debug it, and configure it to work with IntelliSense.

1.  You can download the latest installer from the MSYS2 page or use this **direct link to the installer**.

2.  Run the installer and follow the steps of the installation wizard. Note that MSYS2 requires 64 bit Windows 8.1 or newer.

3.  In the wizard, choose your desired Installation Folder. Record this directory for later. In most cases, the recommended directory is acceptable. The same applies when you get to setting the start menu shortcuts step. When complete, ensure the **Run MSYS2 now** box is checked and select **Finish**. This will open a MSYS2 terminal window for you.

4.  In this terminal, install the MinGW-w64 toolchain by running the following command:

        pacman -S --needed base-devel mingw-w64-x86_64-toolchain

5.  Accept the default number of packages in the `toolchain` group by pressing Enter.

6.  Enter `Y` when prompted whether to proceed with the installation.

7.  Add the path to your MinGW-w64 `bin` folder to the Windows `PATH` environment variable by using the following steps:

    1.  In the Windows search bar, type **Settings** to open your Windows Settings.
    2.  Search for **Edit environment variables for your account**.
    3.  In your **User variables**, select the `Path` variable and then select **Edit**.
    4.  Select **New** and add the MinGW-w64 destination folder you recorded during the installation process to the list. If you used the default settings above, then this will be the path: `C:\msys64\mingw64\bin`.
    5.  Select **OK** to save the updated PATH. You will need to reopen any console windows for the new PATH location to be available.

### Check your MinGW installation

To check that your MinGW-w64 tools are correctly installed and available, open a **new** Command Prompt and type:

    gcc --version
    g++ --version
    gdb --version

You should see output that states which versions of GCC, g++ and GDB you have installed. If this is not the case:

1.  Make sure your PATH variable entry matches the MinGW-w64 binary location where the toochain was installed. If the compilers do not exist at that PATH entry, make sure you followed the previous instructions.
2.  If `gcc` has the correct output but not `gdb`, then you need to install the packages you are missing from the MinGW-w64 toolset.
    - If on compilation you are getting the "The value of miDebuggerPath is invalid." message, one cause can be you are missing the `mingw-w64-gdb` package.

## Create a Hello World app

First, lets get a project set up.

1.  Launch a Windows command prompt (Enter **Windows command prompt** in the Windows search bar), then
2.  Run the following commands. These will create an empty folder called `projects` where you can place all your VS Code projects. There, the next commands will create and navigate to a sub-folder called `helloworld`. From there, you will open `helloworld` directly in VS Code.

<!-- -->

    mkdir cpts121
    code .

The "code ." command opens VS Code in the current working folder, which becomes your "workspace". Accept the Workspace Trust dialog by selecting **Yes, I trust the authors** since this is a folder you created.

### Add a source code file

In the File Explorer title bar, select the **New File** button and name the file `helloworld.cpp`.

### Add hello world source code

Now paste in this source code:

<div>

<div>

\#include \<stdio.h\>

</div>

<div>

int main() {

</div>

<div>

   // printf() displays the string inside quotation

</div>

<div>

    printf("Hello, World!");

</div>

<div>

   return 0;

</div>

<div>

}

</div>

</div>

     

Now press Ctrl+S to save the file. Notice how the file you just added appears in the **File Explorer** view (Ctrl+Shift+E) in the side bar of VS Code:

You can also enable Auto Save to automatically save your file changes, by selecting **File** \> **Auto Save**. You can find out more about the other views in the VS Code User Interface documentation.

> **Note**: When you save or open a C++ file, you may see a notification from the C/C++ extension about the availability of an Insiders version, which lets you test new features and fixes. You can ignore this notification by selecting the `X` (**Clear Notification**).

## Explore IntelliSense

IntelliSense is a tool to help you code faster and more efficently by adding code editing features such as code completion, parameter info, quick info, and member lists.

To see IntelliSense in action, hover over `vector` or `string` to see their type information. If you type `msg.` in line 10, you can see a completion list of recommended member functions to call, all generated by IntelliSense:

You can press the Tab key to insert a selected member. If you then add open parenthesis, IntelliSense will show information on which arguments are required.

If IntelliSense is not already configured, open the Command Palette (Ctrl+Shift+P) and enter **Select IntelliSense Configuration**. From the dropdown of compilers, select `Use gcc.exe` to configure.

## Run helloworld.cpp

Remember, the C/C++ extension uses the C++ compiler you have installed on your machine to build your program. Make sure you have completed the "Installing the MinGW-w64 toolchain" step before attempting to run and debug `helloworld.c` in VS Code.

1.  Open `helloworld.cpp` so that it is the active file.

2.  Press the play button in the top right corner of the editor.

3.  Choose **C/C++: g++.exe build and debug active file** from the list of detected compilers on your system.

You'll only be asked to choose a compiler the first time you run `helloworld.c`. This compiler will be set as the "default" compiler in `tasks.json` file.

1.  After the build succeeds, your program's output will appear in the integrated **Terminal**.

Congratulations! You've just run your first C++ program in VS Code!

## Debug helloworld.cpp

To debug your code,

1.  Go back to `helloworld.c` so that it is the active file.

2.  Set a breakpoint by clicking on the editor margin or using F9 on the current line.

3.  

4.  From the drop-down next to the play button, select **Debug C/C++ File**.

5.  Choose **C/C++: g++ build and debug active file** from the list of detected compilers on your system (you'll only be asked to choose a compiler the first time you run or debug `helloworld.cpp`).

The play button has two modes: **Run C/C++ File** and **Debug C/C++ File**. It will default to the last-used mode. If you see the debug icon in the play button, you can just select the play button to debug, instead of using the drop-down.

> Some original attachments have no verified public copy in this archive.
