# Imagen del frontend (Nginx liviano)
FROM nginx:alpine

# Archivos estáticos de la interfaz
COPY src/ /usr/share/nginx/html/

# La configuración de Nginx (proxy hacia la API) se monta desde ./config
# mediante un volumen definido en compose.yaml
EXPOSE 80
