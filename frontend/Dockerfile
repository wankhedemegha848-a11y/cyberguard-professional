

FROM nginx:alpine

# Copy frontend website files
COPY . /usr/share/nginx/html/

# Configure Nginx reverse proxy
COPY nginx.conf /etc/nginx/conf.d/default.conf

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]

