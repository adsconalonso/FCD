# 📋 Plan de Desarrollo: Página Selectora de Enlaces (Link in Bio) — Finanzas con Diego

> **Referencias visuales y de flujo:**
> - 📱 **Referencia de Diseño Visual:** [Captura de pantalla 2026-11-19 a las 5.56.54 p.m..png](file:///home/alonso/proyectos/DESARROLLOS%20SITIOS%20WEB/02.%20FCD%20PRINCIPAL/Captura%20de%20pantalla%202026-11-19%20a%20las%205.56.54%E2%80%AFp.m..png)
> - 🔀 **Diagrama de User Flow Oficial:** [WhatsApp Image 2026-11-19 at 6.33.25 PM.jpeg](file:///home/alonso/proyectos/DESARROLLOS%20SITIOS%20WEB/02.%20FCD%20PRINCIPAL/WhatsApp%20Image%202026-11-19%20at%206.33.25%20PM.jpeg)
> - 📍 **Archivo a construir:** [links.html](file:///home/alonso/proyectos/DESARROLLOS%20SITIOS%20WEB/02.%20FCD%20PRINCIPAL/links.html) (sirve para los slugs `/empieza` y `/links`)
> - 🌐 **URL Canónica prevista:** `https://www.finanzascondiego.co/empieza` (con alias/redirección `/links`)

---

## 1. 🔀 User Flow Completo y Alcance del Desarrollo

Comprendiendo el diagrama de flujo provisto, el usuario llega desde el enlace de la biografía en redes sociales (`finanzascondiego.co/empieza`) a una **Página Selectora (Foto + 2 botones principales)**. Desde allí, el usuario elige su camino de interés.

> [!IMPORTANT]
> **Delimitación del Alcance:**  
> La página que estamos desarrollando aquí es la **Página Selectora**. Su misión técnica y de conversión es presentar a Diego con autoridad, sin fricción, y dirigir de forma limpia e inmediata a los dos destinos:
> 1. **Botón Asesoría:** Lleva directo a `https://www.finanzascondiego.co/asesorias`.
> 2. **Botón Curso:** Lleva directo a `https://www.finanzascondiego.co/curso`.
> 
> Las etapas posteriores que muestra el flujo (ofertas de \$297.000 y \$197.000 COP, pagos por Wompi, WhatsApp para resolver dudas, agendamiento de cupos vie/sáb y acceso automático al curso) ocurren **dentro de cada una de esas dos páginas de destino y sus pasarelas**. Este contexto nos permite diseñar los botones y el microcopy de la selectora alineados con lo que el cliente vivirá a continuación.

### Diagrama de Flujo del Ecosistema (User Journey)

```mermaid
flowchart TD
    Bio["🔗 <b>Link de la bio</b><br>finanzascondiego.co/empieza"] --> Selector["📱 <b>PÁGINA SELECTORA</b><br>(Foto + Bio + 2 Botones)<br><i>*Objetivo de este desarrollo*</i>"]
    
    Selector -->|"Opción 1: Clic"| Asesorias["🟢 <b>Página /asesorias</b><br>Lee y baja a la oferta"]
    Selector -->|"Opción 2: Clic"| Curso["🟣 <b>Página /curso</b><br>Lee y baja a la oferta"]
    
    subgraph Funnel_Asesoria["Ruta Posterior: Asesoría Personalizada"]
        Asesorias --> OfertaA["<b>Oferta $297.000 COP</b><br>Pagar o preguntar"]
        OfertaA -->|"Pago directo"| WompiA["<b>Pago Wompi</b><br>pago-asesoria"]
        OfertaA -->|"¿Dudas previas?"| WAA["<b>WhatsApp</b><br>Tengo una duda"]
        WompiA --> Agenda["<b>Agenda su cupo</b><br>Viernes o sábado"]
    end
    
    subgraph Funnel_Curso["Ruta Posterior: Sistema de Despegue Financiero"]
        Curso --> OfertaC["<b>Oferta $197.000 COP</b><br>Pagar o preguntar"]
        OfertaC -->|"Pago directo"| WompiC["<b>Pago Wompi</b><br>pago-curso"]
        OfertaC -->|"¿Dudas previas?"| WAC["<b>WhatsApp</b><br>Tengo una duda"]
        WompiC --> Acceso["<b>Acceso al curso</b><br>Automático"]
    end

    classDef bio fill:#1e293b,stroke:#475569,stroke-width:2px,color:#fff;
    classDef selector fill:#0f172a,stroke:#3b82f6,stroke-width:3px,color:#fff;
    classDef asesoria fill:#064e3b,stroke:#10b981,stroke-width:2px,color:#fff;
    classDef curso fill:#312e81,stroke:#6366f1,stroke-width:2px,color:#fff;
    classDef post fill:#111827,stroke:#374151,stroke-width:1px,color:#e5e7eb;
    
    class Bio bio;
    class Selector selector;
    class Asesorias,OfertaA,WompiA,Agenda asesoria;
    class Curso,OfertaC,WompiC,Acceso curso;
    class WAA,WAC post;
```

---

## 2. 🎯 Especificaciones de la Página Selectora (`links.html` / `empieza`)

| Elemento | Especificación Basada en Captura + Flujo | Detalle Técnico / Destino |
| :--- | :--- | :--- |
| **Cabecera Flotante** | Ícono de marca FCD + Botón de compartir interactivo | `Web Share API` nativa móvil con fallback inteligente a copiar URL al portapapeles. |
| **Avatar de Diego** | Foto de perfil circular optimizada con Diego (gorra y camiseta) | Imagen optimizada WebP/PNG en `/img/` con dimensiones fijas (`112x112px`) y `fetchpriority="high"` para LCP. |
| **Handle / Marca** | `@finanzas_condiego` | Tipografía sans-serif bold conectada al perfil oficial de Instagram. |
| **Biografía Oficial** | Copy auténtico y de alta conversión sin humo | _«Empecé cogiendo café. Hoy tengo mis propios negocios.<br>Cometí mil errores con la plata y salí de ahí.<br>Te enseño a superar los tuyos 👇»_ |
| **Botón 1 (Principal - Verde/Esmeralda)** | **Asesoría Financiera Personalizada 1 a 1** | **Destino:** `https://www.finanzascondiego.co/asesorias`<br>• Subtítulo / Microcopy: _Sesión individual para ordenar tus deudas y finanzas_<br>• Badge opcional: _Cupos limitados vie/sáb_ |
| **Botón 2 (Educación - Púrpura/Azul)** | **Sistema de Despegue Financiero (Curso)** | **Destino:** `https://www.finanzascondiego.co/curso`<br>• Subtítulo / Microcopy: _Aprende a gestionar tu dinero paso a paso_<br>• Badge opcional: _Acceso inmediato_ |
| **Barra de Redes Sociales** | Enlaces oficiales con íconos táctiles | • **Instagram:** `@finanzas_condiego`<br>• **TikTok:** `@finanzascondiego`<br>• **YouTube:** Canal oficial<br>• **WhatsApp Directo:** Canal directo para dudas generales |
| **Pie de Página (Branding)** | Identidad sin marcas de terceros | _«Finanzas con Diego · Educación financiera sin humo»_<br>Enlace a la web principal `https://www.finanzascondiego.co` |

---

## 3. 🛡️ Estrategia y Blindaje SEO Técnico ("Cuidado con el SEO")

Siguiendo las directrices del [PLAN_TAREAS_SEO.md](file:///home/alonso/proyectos/DESARROLLOS%20SITIOS%20WEB/02.%20FCD%20PRINCIPAL/PLAN_TAREAS_SEO.md):

1. **Metadatos On-Page de Alta Conversión:**
   - `<title>`: `Finanzas con Diego | Empieza Aquí: Asesorías y Cursos — Diego Tobón` (64 caracteres, óptimo para SERP).
   - `<meta name="description">`: `Empecé cogiendo café. Hoy tengo mis propios negocios. Cometí mil errores con la plata y salí de ahí. Te enseño a superar los tuyos. Asesorías 1:1 y curso práctico.` (165 caracteres).
   - `<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">`
   - `<link rel="canonical" href="https://www.finanzascondiego.co/empieza">`

2. **Open Graph & Twitter Cards:**
   - `og:type`: `profile`
   - `og:site_name`: `Finanzas con Diego`
   - `og:title` y `og:description` optimizados.
   - `og:image`: Imagen oficial en alta resolución (`https://assets.cdn.filesafe.space/gmqyL6r8fVPrn56nZ86W/media/6a5b9b80baf5f6da4074233a.png`).
   - `twitter:card`: `summary_large_image`.

3. **Datos Estructurados (Schema JSON-LD):**
   - `@type: "ProfilePage"` conectado a un nodo `"Person"` (`Diego Tobón`).
   - `sameAs` con perfiles sociales oficiales verificados.
   - Listado de ofertas enlazadas (`hasOfferCatalog` con Asesoría 1:1 y Curso).

4. **Performance & Core Web Vitals:**
   - Atributos explícitos `width="112"` y `height="112"` en el avatar para eliminar Cumulative Layout Shift (`CLS = 0`).
   - Carga ultrarrápida (menos de 100KB en HTML/CSS/JS autocontenido).
   - Tipografía legible con fallback de sistema y Google Fonts optimizada.

5. **Indexación y Rastreo:**
   - Inclusión en [sitemap.xml](file:///home/alonso/proyectos/DESARROLLOS%20SITIOS%20WEB/02.%20FCD%20PRINCIPAL/sitemap.xml) para `/empieza` y `/links`.
   - Permisos en [robots.txt](file:///home/alonso/proyectos/DESARROLLOS%20SITIOS%20WEB/02.%20FCD%20PRINCIPAL/robots.txt).

---

## 4. 🎨 Diseño UI/UX y Sistema de Interacciones ("Anti-Slop")

- **Contenedor Móvil Centrado:** `max-w-md` centrado horizontalmente en pantalla con padding perimetral ergonómico para uso con pulgar (Thumb Zone).
- **Fondo:** Tono neutro suave contemporáneo (`#F8FAFC` o gradiente sutil `#F1F5F9` a `#E2E8F0`) idéntico a la atmósfera de la captura original.
- **Microinteracciones en Botones:**
  - `active:scale-[0.98]` con feedback táctil inmediato.
  - Sombra difusa natural (`box-shadow: 0 4px 14px 0 rgba(0,0,0,0.06)`).
  - Flecha direccional sutil a la derecha (`lucide-chevron-right` o SVG limpio).
- **Toast Feedback:** Mensaje emergente flotante con animación suave al compartir o copiar el enlace ("¡Enlace copiado al portapapeles!").

---

## 5. 🗂️ Archivos a Crear / Modificar

```
02. FCD PRINCIPAL/
├── links.html                      <-- Archivo autocontenido de la Página Selectora
├── img/
│   ├── diego_avatar_linktree.webp  <-- Avatar optimizado para la selectora
│   └── diego_avatar_linktree.png   <-- Fallback PNG
├── sitemap.xml                     <-- Adición de https://www.finanzascondiego.co/empieza y /links
└── PLAN_DESARROLLO_PAGINA_LINKS.md <-- Documento maestro del plan (este archivo)
```

---

## 6. 🧪 Protocolo de Pruebas con Chrome DevTools MCP

Conforme a la regla de verificación web del proyecto:
1. **Servidor local:** Iniciar servidor HTTP en el workspace.
2. **Emulación Móvil:** Comprobar en resolución estándar móvil (390 x 844 px) el ajuste visual, legibilidad, tamaño táctil de botones (mínimo 48px de altura por botón para accesibilidad WCAG) y centrado.
3. **Emulación Desktop:** Comprobar en 1280 x 800 px para verificar que el contenedor se mantenga centrado con estilo Linktree elegante.
4. **Verificación de Enlaces:**
   - Clic en Botón Asesoría redirige correctamente a `/asesorias`.
   - Clic en Botón Curso redirige correctamente a `/curso`.
   - Clic en iconos de redes sociales abren en nueva pestaña con atributos seguros (`target="_blank" rel="noopener noreferrer"`).
5. **Consola y Red:** 0 errores JS en consola, 0 peticiones rotas (código 200 en todos los assets).
6. **Capturas de Pantalla:** Capturar evidencia visual móvil y desktop.

---

## 7. 📝 Matriz para HighLevel (Page Settings en GHL)

| Campo en HighLevel | Valor a Configurar |
| :--- | :--- |
| **Path / URL Slug** | `empieza` (o `links`) |
| **Page Title** | `Finanzas con Diego | Empieza Aquí: Asesorías y Cursos — Diego Tobón` |
| **Meta Description** | `Empecé cogiendo café. Hoy tengo mis propios negocios. Cometí mil errores con la plata y salí de ahí. Te enseño a superar los tuyos. Asesorías 1:1 y curso práctico.` |
| **Canonical URL** | `https://www.finanzascondiego.co/empieza` |
| **OG Image** | `https://assets.cdn.filesafe.space/gmqyL6r8fVPrn56nZ86W/media/6a5b9b80baf5f6da4074233a.png` |

---

## 8. ⏱️ Pasos de Ejecución Inmediata

- [x] **Fase 1:** Extraer y optimizar la imagen del avatar de Diego a `/img/diego_avatar_linktree.webp` y `.png`.
- [x] **Fase 2:** Programar [links.html](file:///home/alonso/proyectos/DESARROLLOS%20SITIOS%20WEB/02.%20FCD%20PRINCIPAL/links.html) y [empieza.html](file:///home/alonso/proyectos/DESARROLLOS%20SITIOS%20WEB/02.%20FCD%20PRINCIPAL/empieza.html) con estructura semántica, los dos botones hacia `/asesorias` y `/curso`, metadatos SEO y Schema JSON-LD.
- [x] **Fase 3:** Registrar las URLs en [sitemap.xml](file:///home/alonso/proyectos/DESARROLLOS%20SITIOS%20WEB/02.%20FCD%20PRINCIPAL/sitemap.xml).
- [x] **Fase 4:** Realizar pruebas de renderizado, enlaces y consola con Chrome DevTools MCP en móvil (390x844) y desktop (1280x800). (0 errores JS, 100% peticiones HTTP 200).
- [x] **Fase 5:** Entregar reporte con capturas visuales y matriz para HighLevel.
