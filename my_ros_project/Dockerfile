
FROM ros:humble-ros-base


WORKDIR /ws


COPY ./src /ws/src
COPY ./launch /ws/launch
COPY ./entrypoint.sh /
COPY ./ssf.sh /              


RUN sed -i 's/\r$//' /entrypoint.sh
RUN sed -i 's/\r$//' /ssf.sh 
RUN find /ws/src -name "*.py" -exec sed -i 's/\r$//' {} +


RUN . /opt/ros/humble/setup.sh && colcon build
RUN chmod +x /ws/install/command_server_pkg/lib/command_server_pkg/command_server


RUN chmod +x /entrypoint.sh
RUN chmod +x /ssf.sh         


ENTRYPOINT ["/entrypoint.sh"]