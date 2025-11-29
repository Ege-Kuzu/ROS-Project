# ROS 2 Docker Mini Project (Assignment 3)

**Name:** EGE KUZU
**Student ID:** 220611021

## Project Description
This project implements a ROS 2 system running inside a Docker container. It consists of three nodes:
1.  **Sensor Publisher:** Publishes random Float32 data on `/sensor_value`.
2.  **Data Processor:** Subscribes to `/sensor_value`, multiplies the data by 2, and publishes it to `/processed_value`.
3.  **Command Server:** A service that takes a float input and returns "HIGH" (if > 10) or "LOW".

## Directory Structure
The project follows a standard ROS 2 workspace structure, including:
* `src/`: Source code for the three packages.
* `launch/`: Launch file to start all nodes.
* `Dockerfile` & `entrypoint.sh`: For containerization.

## How to Run
1.  **Build the Docker Image:**
    ```bash
    docker build -t myrosapp .
    ```

2.  **Run the Container:**
    ```bash
    docker run --rm myrosapp
    ```

## Verification Steps (Inside Container)
To verify the nodes manually:
1.  Enter the running container: `docker exec -it <container_id> bash`
2.  Source the overlay: `source install/setup.bash`
3.  Test commands:
    * `ros2 topic echo /processed_value`
    * `ros2 service call /compute_command command_server_pkg/srv/ComputeCommand "{input: 15.0}"`