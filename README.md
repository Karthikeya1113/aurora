AURORA - Adaptive Urban Reduction & Optimization Research
Welcome to the AURORA project! This is a comprehensive guide to help you get the entire application running on your local machine. Think of this as the "instruction manual" for your new digital twin platform.

1. What is This? (The Big Picture)
Imagine you're building a complex model car. You have the engine (the backend), the car body (the frontend), and a detailed blueprint of how they connect. To make it all work, you need a specialized workshop where every tool and part is perfectly organized.

Docker is that magic workshop.

Instead of you having to manually install a database, a web server, Python, and dozens of other tools (a very difficult and frustrating process), Docker sets up the entire workshop for you with a single command. The docker-compose.yml file is the master list of everything your workshop needs.

2. Before You Begin (Prerequisites)
You only need two pieces of software installed on your computer.

Git: A tool for downloading code. (You've already used this to get the aurora folder!)

Docker Desktop: The application that manages our "magic workshop."

Download Link: https://www.docker.com/products/docker-desktop/

Installation: Download the version for your operating system (Windows or Mac) and follow the installation instructions. You may need to restart your computer. Make sure Docker Desktop is running (you should see a little whale icon in your system tray or menu bar) before you proceed.

3. How to Run the Application (Step-by-Step)
Follow these steps exactly. You will do this from a command-line tool.

On Windows: Use Git Bash (the black window you've been using).

On Mac/Linux: Use the Terminal application.

Step 1: Open Your Command Line & Navigate to the Project
First, you need to "be inside" the main aurora folder in your command line.

# This command moves you from your home folder into the project folder.
# You only need to do this once per session.
cd aurora

Step 2: Build and Start the "Workshop"
This is the most important command. It reads your docker-compose.yml file and builds and starts all the services (database, backend, frontend, etc.).

# This command tells Docker to bring up your entire application stack.
# The '--build' flag tells it to build the containers from your Dockerfiles.
# The '-d' (or --detach) flag runs it in the background so you can continue to use your terminal.
docker-compose up --build -d

You will see a LOT of text as Docker downloads and builds everything. This might take 5-10 minutes the very first time you run it. Be patient! When it's finished, you'll see several lines that say "done" or "healthy" and you'll be able to type again.

Your entire application is now running in the background!

Step 3: Set Up the Database
The application is running, but the database is currently empty. We need to run the "database blueprints" (the migration files you created) to build our tables.

This command tells Docker to "execute" a command inside the running aurora-backend-1 container.

# This command runs the 'alembic upgrade head' command inside your backend container.
# 'alembic upgrade head' tells our database tool to apply all new migrations.
docker-compose exec aurora-backend-1 alembic upgrade head

You should see some output with lines that say INFO [alembic.runtime.migration] ... Running upgrade ... -> .... This confirms your users and projects tables have been created.

4. You're Done! Access the Application
The entire system is now running and fully set up.

Access the Frontend: Open your web browser (like Chrome or Firefox) and go to this address:

http://localhost:8081

You should see the AURORA loading screen, which will then redirect you to the Sign Up or Login page. You can now create an account and log in!

5. How to Stop the Application
When you are finished using the application, you can shut down the entire "workshop" with a single command from your aurora folder.

# This command tells Docker to gracefully stop and remove all the containers.
docker-compose down

This will not delete your data, so the next time you run docker-compose up -d, your users and projects will still be there.