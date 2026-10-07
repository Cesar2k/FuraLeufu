# Fura Leufu Rafting — Sitio web

Landing page para **Fura Leufu Rafting**, empresa de rafting y kayak que opera en el Río Aluminé (Neuquén, Patagonia Argentina).

## Descripción

Sitio de una sola página pensado para que el visitante conozca la empresa, vea los recorridos disponibles y haga su reserva por WhatsApp, teléfono o correo electrónico.

### Secciones

- **Inicio:** portada con imagen de fondo y botón de reserva.
- **Quiénes somos:** presentación del equipo y sus puntos fuertes (guías certificados, seguridad, propuestas para familias).
- **Recorridos:** tarjetas con el Circuito Superior (clase III y IV) y el Circuito Abra Ancha (clase II y III).
- **Galería:** fotos con visor ampliado (lightbox).
- **Ubicación:** mapa de Google Maps integrado.
- **Contacto y reservas:** teléfono, correo electrónico y enlace directo a WhatsApp.

## Funcionalidades

- Diseño adaptable a celulares, tablets y computadoras, con menú desplegable en móviles.
- Animaciones de aparición al desplazarse por la página.
- Galería con visor de imágenes ampliadas.
- Botón flotante de redes sociales y botón para volver arriba.
- Accesibilidad: enlace para saltar al contenido, etiquetas `aria` y textos alternativos en las imágenes.

## Rendimiento y SEO

- Imágenes en formato **WebP** con respaldo en JPG, usando `<picture>`.
- Carga diferida (`loading="lazy"`) de las imágenes que no se ven al abrir la página.
- Precarga de la imagen principal para mejorar el tiempo de carga percibido.
- Metadatos de descripción y **Open Graph** para que el enlace se vea bien al compartirlo en redes.
- `optimize_images.py`: script en Python usado para optimizar las imágenes del sitio.

## Tecnologías

- HTML5
- CSS3
- JavaScript (sin frameworks)
- Python (optimización de imágenes)
- Google Fonts (Poppins) y Google Maps

## Estructura

```
├── css/
│   └── style.css
├── img/
├── index.html
├── script.js
└── optimize_images.py
```

## Cómo verlo localmente

1. Clonar el repositorio:
   ```
   git clone https://github.com/Cesar2k/FuraLeufu.git
   ```
2. Abrir `index.html` en el navegador.

## Autor

**César Fiad** — [GitHub](https://github.com/Cesar2k) · [LinkedIn](https://www.linkedin.com/in/CesarFiad)
