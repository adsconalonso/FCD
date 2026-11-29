# 📌 Plan de Tareas SEO & Adaptación Modular HighLevel — Finanzas con Diego

> **Objetivo:** Resolver el problema crítico de indexación en Google (título "Header Module"), dotar a cada página de su propio SEO/CSS/JS autocontenido, blindar los módulos globales y preparar la re-indexación forzada en Google Search Console.

---

## 📊 Resumen de Tareas por Estado y Prioridad

| Prioridad | Total Tareas | Pendientes | En Progreso | Completadas |
| :--- | :---: | :---: | :---: | :---: |
| 🔴 **CRÍTICO** | 6 | 0 | 0 | 6 |
| 🟠 **ALTO** | 8 | 0 | 0 | 8 |
| 🟡 **MEDIO** | 4 | 1 | 0 | 3 |
| 🟢 **BAJO** | 4 | 2 | 0 | 2 |

---

## 🔴 FASE 1: Desinfección de Módulos Globales (Prioridad: CRÍTICA)
*Meta: Evitar de raíz que Google y HighLevel tomen metadatos falsos o títulos de desarrollo como títulos de las páginas.*

- [x] **T-01** [header.html](file:///Users/alonso/PROYECTOS%20-%20SOLOPLENEUR%20/DESARROLLOS%20SITIOS%20WEB/02.%20FCD%20PRINCIPAL/header.html): Retirar etiquetas `<title>Header Module</title>`, `<meta charset>` y `<meta name="viewport">` del módulo para evitar que HighLevel las inyecte en el `<head>` de la página.
- [x] **T-02** [header.html](file:///Users/alonso/PROYECTOS%20-%20SOLOPLENEUR%20/DESARROLLOS%20SITIOS%20WEB/02.%20FCD%20PRINCIPAL/header.html): Limpiar código para dejarlo como componente puro `<nav id="main-header-nav">` con estilos encapsulados y script de navegación global.
- [x] **T-03** [footer.html](file:///Users/alonso/PROYECTOS%20-%20SOLOPLENEUR%20/DESARROLLOS%20SITIOS%20WEB/02.%20FCD%20PRINCIPAL/footer.html): Retirar etiquetas `<title>Footer Module</title>` y estructura redundante de documento completo.
- [x] **T-04** [footer.html](file:///Users/alonso/PROYECTOS%20-%20SOLOPLENEUR%20/DESARROLLOS%20SITIOS%20WEB/02.%20FCD%20PRINCIPAL/footer.html): Mantener enlaces canónicos globales, disclaimers legales, enlaces a políticas y derechos reservados.

---

## 🟠 FASE 2: Autocontención y Blindaje SEO Página por Página (Prioridad: CRÍTICA / ALTA)
*Meta: Cada archivo HTML debe contener su propio `<title>` de alto impacto, `<meta description>`, `<link rel="canonical">`, Open Graph completo, Twitter Cards y Schema JSON-LD.*

### 2.1. Home Principal
- [x] **T-05** [index.html](file:///Users/alonso/PROYECTOS%20-%20SOLOPLENEUR%20/DESARROLLOS%20SITIOS%20WEB/02.%20FCD%20PRINCIPAL/index.html) / [Inicio.html](file:///Users/alonso/PROYECTOS%20-%20SOLOPLENEUR%20/DESARROLLOS%20SITIOS%20WEB/02.%20FCD%20PRINCIPAL/Inicio.html): Unificar versión definitiva para eliminar canibalización interna. Sincronizados y enlazados canónicamente a `https://www.finanzascondiego.co/`.
- [x] **T-06** Configurar en el `<head>` de la Home:
  - **Title:** `Finanzas con Diego | Ordena tus Deudas, Dinero y Negocios — Diego Tobón`
  - **Meta Description:** `En 2019 debía más de 450 millones de pesos. Hoy opero negocios reales y te enseño con números a ordenar tus ingresos, deudas, ahorro y primeras inversiones.`
  - **Canonical:** `https://www.finanzascondiego.co/`
  - **Schema JSON-LD:** `Organization` + `Person` (Diego Tobón: biografía, fundador, credenciales) + `WebSite` + `WebPage`.
  - **Open Graph & Twitter:** Tags completos y retrato oficial con branding.

### 2.2. Historia de Diego
- [x] **T-07** [sobre mi.html](file:///Users/alonso/PROYECTOS%20-%20SOLOPLENEUR%20/DESARROLLOS%20SITIOS%20WEB/02.%20FCD%20PRINCIPAL/sobre%20mi.html):
  - **Title:** `Historia de Diego Tobón — De 450M en Deudas a Negocios Reales | Finanzas con Diego`
  - **Meta Description:** `No aprendí de dinero en una universidad. Aprendí perdiendo, debiendo y reconstruyendo desde cero. Conoce la historia real detrás de Finanzas con Diego.`
  - **Canonical:** `https://www.finanzascondiego.co/sobremi`
  - **Schema JSON-LD:** `Person` (autoridad E-E-A-T ampliada, redes sociales, `knowsAbout`) + `ProfilePage` + `BreadcrumbList`.
  - **Open Graph & Twitter:** Imagen y metadatos enfocados en autoridad narrativa.

### 2.3. Curso (Sistema de Despegue Financiero)
- [x] **T-08** [Curso.html](file:///Users/alonso/PROYECTOS%20-%20SOLOPLENEUR%20/DESARROLLOS%20SITIOS%20WEB/02.%20FCD%20PRINCIPAL/Curso.html):
  - **Title:** `Sistema de Despegue Financiero | Curso Práctico con Diego Tobón`
  - **Meta Description:** `Organiza tus ingresos, controla tus deudas, crea tu fondo de ahorro y da tus primeros pasos en inversión con números reales y criterio propio.`
  - **Canonical:** `https://www.finanzascondiego.co/curso`
  - **Schema JSON-LD:** `Course` (nombre, descripción, educador, oferta educativa) + `FAQPage` (7 preguntas frecuentes reales) + `BreadcrumbList`.
  - **Open Graph & Twitter:** Tarjeta de presentación del curso.

### 2.4. Asesorías Personalizadas
- [x] **T-09** [asesoria.html](file:///Users/alonso/PROYECTOS%20-%20SOLOPLENEUR%20/DESARROLLOS%20SITIOS%20WEB/02.%20FCD%20PRINCIPAL/asesoria.html):
  - **Title:** `Asesoría Financiera Personalizada 1 a 1 | Diego Tobón`
  - **Meta Description:** `Revisa tus ingresos, deudas, ahorro y prioridades en una sesión directa y confidencial con Diego Tobón. Plan de acción financiero a tu medida.`
  - **Canonical:** `https://www.finanzascondiego.co/asesorias`
  - **Schema JSON-LD:** `Service` + `FAQPage` (8 preguntas frecuentes reales) + `BreadcrumbList`.
  - **Open Graph & Twitter:** Tarjeta enfocada en asesoría individual.

### 2.5. Mentoría & Talleres (Resolución de páginas huérfanas)
- [x] **T-10** [mentoria.html](file:///Users/alonso/PROYECTOS%20-%20SOLOPLENEUR%20/DESARROLLOS%20SITIOS%20WEB/02.%20FCD%20PRINCIPAL/mentoria.html): Configurar Title, Description, Canonical (`https://www.finanzascondiego.co/mentoria`), Open Graph y Schema `Service`.
- [x] **T-11** [taller-sistema-maestro.html](file:///Users/alonso/PROYECTOS%20-%20SOLOPLENEUR%20/DESARROLLOS%20SITIOS%20WEB/02.%20FCD%20PRINCIPAL/taller-sistema-maestro.html): Configurar Title, Description, Canonical (`https://www.finanzascondiego.co/taller`), Open Graph y Schema `Course`.
- [x] **T-12** [talleresemprendedores.html](file:///Users/alonso/PROYECTOS%20-%20SOLOPLENEUR%20/DESARROLLOS%20SITIOS%20WEB/02.%20FCD%20PRINCIPAL/talleresemprendedores.html): Configurar Title, Description, Canonical (`https://www.finanzascondiego.co/empresas`), Open Graph y Schema `Service`.

### 2.6. Embudos y Lead Magnets
- [x] **T-13** Archivos de `lead magment/` y `embudo deuda/`:
  - Asignados títulos y descripciones diferenciadas únicas a cada archivo.
  - Añadido `<meta name="robots" content="noindex, follow">` a las páginas puente (`puente.html`) y variación duplicada (`trucos-apariencia.html`) para evitar canibalización en Google.
  - Canónicas explícitas en todos los lead magnets.nte o de confirmación interna para que no compitan en la SERP con las páginas monetizables.

---

## 🟡 FASE 3: Rendimiento y Core Web Vitals (Prioridad: MEDIA)
*Meta: Corregir factores que perjudican el puntaje de velocidad móvil y la experiencia de usuario.*

- [x] **T-14** Atributos de dimensiones: Agregados `width` y `height` explícitos a todas las etiquetas `<img>` principales en `index.html`, `sobre mi.html`, `Curso.html` y `asesoria.html` para erradicar el salto de contenido (CLS = 0).
- [x] **T-15** Carga diferida: Aplicado `loading="lazy"` y `decoding="async"` a imágenes debajo del primer pantallazo (*below-the-fold*), y `fetchpriority="high"` a los retratos LCP.
- [ ] **T-16** Reemplazo de Tailwind CDN: Extraer las clases utilizadas a un bloque CSS compilado o minificado autónomo si se desea eliminar la advertencia de desarrollo en consola.
- [x] **T-17** Optimización de activos PNG pesados: `img/diego_blue.png` reducido de 3.7MB a 248KB WebP y `img/diego_transparent.png` de 2.6MB a 272KB WebP (reducción superior al 90%).

---

## 🟢 FASE 4: Rastreo y Sitemaps (Prioridad: ALTA)
*Meta: Dar a Google la hoja de ruta exacta de indexación.*

- [x] **T-18** [sitemap.xml](file:///Users/alonso/PROYECTOS%20-%20SOLOPLENEUR%20/DESARROLLOS%20SITIOS%20WEB/02.%20FCD%20PRINCIPAL/sitemap.xml): Creado con las 12 URLs canónicas oficiales, prioridades y marcas `lastmod`.
- [x] **T-19** [robots.txt](file:///Users/alonso/PROYECTOS%20-%20SOLOPLENEUR%20/DESARROLLOS%20SITIOS%20WEB/02.%20FCD%20PRINCIPAL/robots.txt): Creado para autorizar rastreo público, restringir páginas puente y declarar el Sitemap oficial.

---

## 📋 FASE 5: Matriz de Copiado Rápido para HighLevel (Page Settings)

Una vez listos los archivos, se utilizará esta tabla de referencia rápida para copiar en los ajustes de HighLevel (*Settings -> SEO Metadata*):

| Página | Path / Slug | Page Title en HighLevel | Meta Description en HighLevel |
| :--- | :--- | :--- | :--- |
| **Home** | `/` | `Finanzas con Diego \| Ordena tus Deudas, Dinero y Negocios` | `En 2019 debía más de 450 millones de pesos. Hoy opero negocios reales y te enseño con números a ordenar tus ingresos, deudas, ahorro y primeras inversiones.` |
| **Historia** | `/sobremi` | `Historia de Diego Tobón — De 450M en Deudas a Negocios Reales` | `No aprendí de dinero en una universidad. Aprendí perdiendo, debiendo y reconstruyendo desde cero. Conoce la historia de Diego Tobón.` |
| **Curso** | `/curso` | `Sistema de Despegue Financiero \| Curso Práctico con Diego Tobón` | `Organiza tus ingresos, controla tus deudas, crea tu fondo de ahorro y da tus primeros pasos en inversión con números reales y criterio propio.` |
| **Asesoría** | `/asesorias` | `Asesoría Financiera Personalizada 1 a 1 \| Diego Tobón` | `Revisa tus ingresos, deudas, ahorro y prioridades en una sesión directa y confidencial con Diego Tobón. Plan de acción financiero a tu medida.` |
| **Taller** | `/taller` | `Sistema Maestro de Control Financiero \| Taller Práctico` | `Aprende a organizar tus ingresos, construir un presupuesto funcional, empezar a ahorrar y controlar tu dinero con un sistema sencillo.` |
| **Empresas** | `/empresas` | `Charlas y Talleres de Finanzas para Empresas y Emprendedores` | `Lleva a tu organización una conversación sobre dinero sin jerga y sin motivación vacía. Charlas y talleres de finanzas personales aplicables.` |

---

## 🚀 FASE 6: Re-indexación Forzada en Google Search Console
- [ ] **T-20** Cargar los módulos actualizados en HighLevel.
- [ ] **T-21** Abrir Google Search Console para la propiedad `finanzascondiego.co`.
- [ ] **T-22** Ir a **Inspección de URLs** e ingresar `https://www.finanzascondiego.co/`.
- [ ] **T-23** Hacer clic en **"Probar URL en vivo"** para verificar que el título ya no sea "Header Module".
- [ ] **T-24** Pulsar **"Solicitar indexación"** para acelerar el reemplazo en la SERP de Google.
