# Use an official Nginx image as the base.
# Nginx is a very fast and popular web server.
FROM nginx:1.25-alpine

# Remove the default Nginx welcome page.
RUN rm /etc/nginx/conf.d/default.conf

# Copy our custom Nginx configuration file.
# COPY nginx.conf /etc/nginx/conf.d

# Copy all our HTML, CSS, and JS files into the web server's public directory.
COPY . /usr/share/nginx/html

# Tell Docker that the container will listen on port 80 (the default for web traffic).
EXPOSE 80

# The command to start the Nginx server when the container starts.
CMD ["nginx", "-g", "daemon off;"]

