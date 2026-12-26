"""Genera docs/index.html (portafolio bilingue ES/EN).

Uso:  python scripts/build_web.py
El contenido vive en este archivo; estilos en docs/style.css y efectos en docs/app.js.
"""
from html import escape
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / "docs"


def t(es, en):
    """Texto en los dos idiomas; el CSS muestra solo el activo."""
    return f'<span lang="es">{escape(es)}</span><span lang="en">{escape(en)}</span>'


def bx(name):
    return f'<i class="bx {name}" aria-hidden="true"></i>'


def link(url, icon, label):
    return f'<a class="btn" href="{url}" target="_blank" rel="noopener">{bx(icon)} {label}</a>'


GH = "https://github.com/"
ORG = GH + "Zer0-Knowledge-Hack/"
BLOG = "https://lpericena.blogspot.com/"
AWS = "https://builder.aws.com/post/"
RAW = "https://raw.githubusercontent.com/Pericena/"
BIMG = "https://blogger.googleusercontent.com/img/"

SOCIAL = [
    ("GitHub", "bxl-github", "https://github.com/Pericena"),
    ("LinkedIn", "bxl-linkedin-square", "https://www.linkedin.com/in/lpericena"),
    ("Blogger", "bxl-blogger", BLOG),
    ("AWS Builder", "bxl-aws", "https://builder.aws.com/community/@luishino"),
    ("X", "bxl-twitter", "https://twitter.com/Lpericena"),
    ("Instagram", "bxl-instagram", "https://instagram.com/lpericena"),
    ("Facebook", "bxl-facebook-circle", "https://facebook.com/100009309755063"),
]

# (periodo, rol es, rol en, empresa, destacado, [(es, en)], etiquetas)
EXPERIENCE = [
    ("2026", "Pentesting Web", "Web Penetration Testing", "BBConf · Bolivia Blockchain Conference", None,
     [("Evaluación de seguridad de una plataforma web con pagos y juegos.", "Security assessment of a web platform with payments and games."),
      ("Validación controlada de hallazgos y reporte técnico.", "Controlled validation of findings and technical reporting.")],
     ["Web Security", "Reporting"]),
    ("2026", "Pentesting Web y Móvil", "Web & Mobile Penetration Testing", "Nexo · Unidad de Emprendimiento y Tecnología Avanzada", None,
     [("Pruebas de seguridad en aplicaciones web y móviles y en servicios expuestos.", "Security testing of web and mobile apps and exposed services."),
      ("Recomendaciones técnicas para mitigar riesgos.", "Technical recommendations to mitigate risks.")],
     ["Web", "Mobile", "Hardening"]),
    ("2025 – 2026", "Seguridad de la Información", "Information Security", "Tigo Bolivia · Telecom",
     ("35+", "controles SOX", "SOX controls"),
     [("Seguimiento y revisión de más de 35 controles SOX para auditoría.", "Tracked and reviewed more than 35 SOX controls for audit."),
      ("Participación en 4 análisis de impacto al negocio (BIA).", "Took part in 4 business impact analyses (BIA)."),
      ("Evidencias alineadas al NIST Cybersecurity Framework.", "Evidence aligned to the NIST Cybersecurity Framework."),
      ("Automatización con Python, Bash y PowerShell.", "Automation with Python, Bash and PowerShell.")],
     ["SOX", "NIST CSF", "BIA", "Python", "PowerShell"]),
    ("2024 – 2025", "DevOps / Security Engineer", "DevOps / Security Engineer", "Ágora Soluciones S.A.", None,
     [("Despliegues automatizados con Python y mejora de procesos DevOps.", "Automated deployments with Python and improved DevOps processes."),
      ("Gestión de contenedores Docker en producción.", "Managed Docker containers in production."),
      ("Seguridad integrada en desarrollo y despliegue (DevSecOps).", "Built security into development and deployment (DevSecOps).")],
     ["Docker", "CI/CD", "DevSecOps"]),
    ("2024", "Frontend Developer", "Frontend Developer", "Locoto S.A. · Startup", None,
     [("Módulos web con Astro y Tailwind CSS a partir de diseños en Figma.", "Web modules with Astro and Tailwind CSS from Figma designs.")],
     ["Astro", "Tailwind CSS", "Figma"]),
    ("2016 – 2022", "Desarrollo web", "Web development", "AIESEC en Bolivia · Sinapsis Digital", None,
     [("Interfaces con PHP, Laravel y Bootstrap (AIESEC, 2022).", "Interfaces with PHP, Laravel and Bootstrap (AIESEC, 2022)."),
      ("Sitios WordPress, HTML y CSS (Sinapsis Digital, 2016–2017).", "WordPress, HTML and CSS sites (Sinapsis Digital, 2016–2017).")],
     ["PHP", "Laravel", "WordPress"]),
]

FILTERS = [("all", "Todos", "All"), ("stellar", "Stellar", "Stellar"), ("web3", "Web3", "Web3"),
           ("security", "Seguridad", "Security"), ("cloud", "Cloud / AWS", "Cloud / AWS"),
           ("ai", "IA", "AI"), ("web", "Web", "Web")]


def project(pid, title, cats, image, icon, summary, problem, features, role, stack, links, badge=None):
    return dict(id=pid, title=title, cats=cats, image=image, icon=icon, summary=summary, problem=problem,
                features=features, role=role, stack=stack, links=links, badge=badge)


PROJECTS = [
    project("puls3", "puls3", "stellar web3 ai", "img/puls3.jpg", "bx-bot",
            ("El hub de agentes de IA sobre Stellar: se crean, se descubren y se pagan en USDC.", "The AI agent hub on Stellar: create agents, find them and pay them in USDC."),
            ("Los agentes de IA son difíciles de encontrar, de verificar y de pagar con montos pequeños.", "AI agents are hard to find, hard to trust and awkward to pay in small amounts."),
            [("Agent Studio para definir, probar y desplegar agentes.", "Agent Studio to define, test and deploy agents."),
             ("Identidad on-chain y billetera Stellar propia para cada agente.", "Own on-chain identity and Stellar wallet for every agent."),
             ("Marketplace con reputación y pago por tarea verificado on-chain.", "Marketplace with reputation and on-chain verified pay-per-task.")],
            ("Equipo Zer0-Knowledge-Hack. 59 commits: servidor en Dart, SDK TypeScript (configuración mainnet y protección de red), contratos Soroban y documentación.", "Zer0-Knowledge-Hack team. 59 commits: Dart server, TypeScript SDK (mainnet config and network guard), Soroban contracts and docs."),
            ["Stellar", "Soroban", "Rust", "Dart", "TypeScript"],
            [("https://puls3.org", "bx-link-external", "puls3.org"), (ORG + "puls3", "bxl-github", "GitHub")]),
    project("zip0", "ZIP-0", "stellar web3", "img/zip0.jpg", "bx-transfer",
            ("Rieles de liquidación transfronteriza en USDC entre cadenas EVM y Stellar.", "Cross-border USDC settlement rails between EVM chains and Stellar."),
            ("Las instituciones pierden dinero y tiempo en la cadena de bancos intermediarios.", "Institutions lose money and time in the correspondent banking chain."),
            [("Bóveda de liquidación on-chain desplegada en testnet.", "On-chain settlement vault deployed on testnet."),
             ("Relayer off-chain, gateway REST y SDK tipado.", "Off-chain relayer, REST gateway and typed SDK."),
             ("Prototipo de hackathon: no mueve fondos reales.", "Hackathon prototype: it moves no real funds.")],
            ("Equipo Zer0-Knowledge-Hack. Persistencia del estado de pagos en el relayer, pruebas de integración CCTP y pago real de demostración en testnet.", "Zer0-Knowledge-Hack team. Payment state persistence in the relayer, CCTP integration tests and a real demo payment on testnet."),
            ["Solidity", "TypeScript", "Stellar", "EVM"],
            [("https://zip-0.pages.dev/", "bx-link-external", "Demo"), ("https://youtu.be/yX7G3O1c4tg", "bxl-youtube", "Video"), (ORG + "ZIP-0", "bxl-github", "GitHub")],
            ("3.er lugar + bounty Avalanche · Ethereum Bolivia 2026", "3rd place + Avalanche bounty · Ethereum Bolivia 2026")),
    project("otterpot", "OtterPot", "web3", "img/otterpot.jpg", "bx-group",
            ("Retos entre amigos con un pozo compartido que genera rendimiento, dentro de Telegram.", "Group challenges with a shared yield-bearing prize pool, inside Telegram."),
            ("En las apuestas entre amigos alguien guarda el dinero y decide quién ganó, sin transparencia.", "In friendly bets someone holds the money and picks the winner, with no transparency."),
            [("Contratos en Rust (Arbitrum Stylus).", "Smart contracts in Rust (Arbitrum Stylus)."),
             ("El capital genera rendimiento en Aave V3.", "Pooled capital earns yield on Aave V3."),
             ("Bot de Telegram y orquestación en Cloudflare Workers.", "Telegram bot orchestrated with Cloudflare Workers.")],
            ("Equipo Zer0-Knowledge-Hack. Landing y pantallas de la app, internacionalización ES/EN, versión móvil, optimización de imágenes y documentación.", "Zer0-Knowledge-Hack team. Landing and app screens, ES/EN internationalization, mobile layout, image optimization and docs."),
            ["Rust", "Stylus", "Arbitrum", "Aave V3", "Telegram"],
            [("https://otterpot.web.app/", "bx-link-external", "Demo"), (ORG + "otter-pot", "bxl-github", "GitHub")],
            ("2.º lugar · ETH Lima 2026", "2nd place · ETH Lima 2026")),
    project("kalea", "Kalea", "stellar web3", "img/kalea.jpg", "bx-money",
            ("API B2B para convertir moneda local y USDC en Latinoamérica.", "B2B ramp API between local currency and USDC in Latin America."),
            ("Integrar entradas y salidas de dinero local en un producto es complejo.", "Adding local on-ramps and off-ramps to a product is complex."),
            [("Escrow en Soroban desplegado en testnet.", "Soroban escrow deployed on testnet."),
             ("El dinero local se mueve entre usuarios y comerciantes, sin custodia de Kalea.", "Local money moves between users and merchants; Kalea never holds it."),
             ("Proyecto en etapa temprana.", "Early-stage project.")],
            ("Equipo Zer0-Knowledge-Hack. Inicio de sesión de comerciantes con tokens de Privy y mensajes firmados con billetera Solana, y documentación web para desarrolladores.", "Zer0-Knowledge-Hack team. Merchant sign-in with Privy access tokens and Solana wallet messages, plus web developer docs."),
            ["Stellar", "Soroban", "Rust", "TypeScript", "Astro"],
            [("https://getkalea.pages.dev", "bx-link-external", "Demo"), (ORG + "KALEA", "bxl-github", "GitHub")]),
    project("stellar-elite", "Stellar Elite: Event Pass & RWA Launchpad", "stellar web3",
            BIMG + "a/AVvXsEhXewFtr8ZEv5Xofiz7Y59P_UzRF4Cd-MPAAzXjzMhe1kzxirhBEvTAGIhYBGPBIdWmZFaxJBpS5gwA5JqrWZPuP5_HrGII73lhazpkN5xvcvgfPJUZP8Z6McBeGKhlhEENKrjc3ATt29J0WTTjBf9iTLRZ6V8sCTuS78BiyFwKTp4DSiOfXxRzBkCZ5EU=s1600", "bx-star",
            ("Smart contracts en Soroban construidos y desplegados en Stellar Testnet.", "Soroban smart contracts built and deployed on Stellar Testnet."),
            ("Llevar un contrato desde la idea hasta una invocación real y comprobable.", "Taking a contract from idea to a real, verifiable invocation."),
            [("Event Pass: un pase que se compra y se usa una sola vez.", "Event Pass: a pass you buy and can use only once."),
             ("RWA Launchpad: regla de inversión mínima de 500 con error AmountTooLow.", "RWA Launchpad: minimum investment rule of 500 with an AmountTooLow error."),
             ("Pruebas del contrato y transacción verificable en el explorador.", "Contract tests and a transaction you can verify on the explorer.")],
            ("Trabajo individual del programa Stellar Elite Bolivia.", "Individual work in the Stellar Elite Bolivia program."),
            ["Soroban", "Rust", "Stellar Testnet"],
            [(BLOG + "2026/09/build-stellar-elite-construyendo-y.html", "bxl-blogger", "Launchpad"), (BLOG + "2026/09/build-stellar-elite-event-pass-en.html", "bxl-blogger", "Event Pass"),
             ("https://stellar.expert/explorer/testnet/contract/CB5SEQH4REXIVHLGZ5MW7O7TFRZV5JM4RWIZAOIMDLA2NHFZDOQ55FUS", "bx-search-alt", "Explorer"), (GH + "Pericena/Stellar-Build", "bxl-github", "GitHub")]),
    project("aws-lab", "AWS Cloud Security Lab", "cloud security", RAW + "aws_builder/HEAD/cloud_security_lab/docs/kiro-aws-audit-flow.svg", "bxl-aws",
            ("Auditor de solo lectura para servidores Ubuntu/Debian y cuentas AWS.", "Read-only auditor for Ubuntu/Debian servers and AWS accounts."),
            ("Saber qué configuraciones necesitan revisión sin modificar nada.", "Knowing which settings need review without changing anything."),
            [("Revisa usuarios, SSH, firewall, servicios y permisos en Linux.", "Checks Linux users, SSH, firewall, services and permissions."),
             ("Inventario de EC2, IAM, S3, CloudTrail, GuardDuty y Security Hub.", "Inventories EC2, IAM, S3, CloudTrail, GuardDuty and Security Hub."),
             ("Evidencia en JSON con respaldo y sumas SHA-256.", "JSON evidence with a backup archive and SHA-256 sums.")],
            ("Autor, único contribuidor del repositorio.", "Author and sole contributor of the repository."),
            ["AWS", "Python", "Shell", "Linux"],
            [(GH + "Pericena/aws_builder/tree/HEAD/cloud_security_lab", "bxl-github", "GitHub"), ("https://youtube.com/shorts/OYOv5CxavpM", "bxl-youtube", "Video")]),
    project("portscanner", "PortScanner", "security ai", RAW + "PortScanner/main/screencapture/screencapture-127-0-0-1-5200-2024-12-29-19_29_35.png", "bx-radar",
            ("Escáner de puertos con análisis de vulnerabilidades asistido por IA.", "Port scanner with AI-assisted vulnerability analysis."),
            ("Interpretar los resultados de Nmap requiere tiempo y experiencia.", "Reading Nmap results takes time and experience."),
            [("Escaneos con Nmap desde una interfaz web.", "Nmap scans from a web interface."),
             ("Clasificación de hallazgos con OpenAI.", "Findings classified with OpenAI."),
             ("Reportes con gráficos. Úsalo solo en redes autorizadas.", "Reports with charts. Use only on authorized networks.")],
            ("Repositorio propio, con un segundo contribuidor.", "My repository, with a second contributor."),
            ["Python", "Flask", "Nmap", "OpenAI", "Docker"],
            [(GH + "Pericena/PortScanner", "bxl-github", "GitHub"), (BLOG + "2025/01/portscanner-explorando-la-seguridad-con.html", "bxl-blogger", "Blog")]),
    project("ciclopeclic", "CiclopeClic", "security ai", RAW + "CiclopeClic/main/img/screencapture/screencapture-1.png", "bx-shield-quarter",
            ("Concienciación contra phishing para auditorías internas autorizadas.", "Phishing awareness training for authorized internal audits."),
            ("Las personas necesitan practicar para reconocer enlaces engañosos.", "People need practice to recognize deceptive links."),
            [("Enlaces de simulación controlados.", "Controlled simulation links."),
             ("Mensajes de entrenamiento asistidos por IA.", "AI-assisted training messages.")],
            ("Autor, único contribuidor del repositorio.", "Author and sole contributor of the repository."),
            ["Python", "Flask", "HTML"],
            [(GH + "Pericena/CiclopeClic", "bxl-github", "GitHub"), (BLOG + "2024/02/ciclopeclic-generador-de-enlaces-con-ia.html", "bxl-blogger", "Blog")]),
    project("dappdoctor", "DApp Doctor", "web3", "img/dappdoctor.jpg", "bx-pulse",
            ("Diagnóstico de solo lectura de la configuración RPC de una dApp.", "Read-only diagnosis of a dApp's RPC configuration."),
            ("Una dApp mal configurada no se cae: muestra números equivocados.", "A misconfigured dApp does not crash: it shows wrong numbers."),
            [("Seis comprobaciones verificadas en Base.", "Six checks verified on Base."),
             ("Comparación antes y después de corregir.", "Before/after comparison of the fix."),
             ("Creado para el hackathon Burning Token de NERDCONF.", "Built for NERDCONF's Burning Token hackathon.")],
            ("Colaborador del equipo: escucha directa de RPC e integración de ramas.", "Team contributor: direct RPC listener and branch integration."),
            ["TypeScript", "JavaScript", "RPC"],
            [("https://dapp-doctor.vercel.app", "bx-link-external", "Demo"), (ORG + "dapp-doctor", "bxl-github", "GitHub")]),
    project("pulse", "pulse", "web3 ai", "img/pulse.jpg", "bx-store",
            ("Marketplace para contratar agentes DeFi en BNB Smart Chain.", "Marketplace to hire DeFi agents on BNB Smart Chain."),
            ("Encontrar, comparar y contratar un agente DeFi en un solo lugar.", "Finding, comparing and hiring a DeFi agent in one place."),
            [("Cuatro categorías: rebalanceo, grid trading, yield y health factor.", "Four categories: rebalancing, grid trading, yield and health factor."),
             ("Contratación on-chain en testnet.", "On-chain hiring on testnet.")],
            ("Equipo Zer0-Knowledge-Hack. Contratación en BSC testnet, interfaz del marketplace y conexión con la API.", "Zer0-Knowledge-Hack team. Hiring on BSC testnet, marketplace UI and API connection."),
            ["React", "TypeScript", "BNB Chain"],
            [("https://pulse-94i.pages.dev/", "bx-link-external", "Demo"), (ORG + "pulse", "bxl-github", "GitHub")]),
    project("hermes", "Hermes Wallbit", "ai web3", None, "bx-conversation",
            ("Agente conversacional sobre la API de Wallbit que opera previa confirmación humana.", "Conversational agent on the Wallbit API that trades only after human confirmation."),
            ("Consultar una cuenta de inversión y operar desde un chat.", "Checking an investment account and acting from a chat."),
            [("Corre en Cloudflare Workers, con un objeto aislado por chat.", "Runs on Cloudflare Workers with an isolated object per chat."),
             ("La compra requiere confirmación de la persona.", "Every purchase needs the person's confirmation.")],
            ("Equipo Zer0-Knowledge-Hack. Agente de WhatsApp sobre la API de Wallbit.", "Zer0-Knowledge-Hack team. WhatsApp agent on the Wallbit API."),
            ["TypeScript", "Cloudflare Workers", "Workers AI"],
            [(ORG + "hermes_wallbit", "bxl-github", "GitHub")]),
    project("agroclima", "AgroClima Santa Cruz", "ai web", "img/agroclima.jpg", "bx-leaf",
            ("Apoyo a decisiones agroclimáticas para productores de soja.", "Agroclimatic decision support for soybean producers."),
            ("El clima manda y las decisiones de siembra llegan tarde.", "Weather rules and planting decisions come too late."),
            [("Datos de NASA POWER y pronóstico de Open-Meteo.", "NASA POWER data and Open-Meteo forecast."),
             ("Semáforo por etapa del cultivo con explicaciones claras.", "Per-stage traffic light with plain explanations."),
             ("Prototipo para el Hackathon Regional 2026.", "Prototype for the 2026 Regional Hackathon.")],
            ("Autor, único contribuidor del repositorio.", "Author and sole contributor of the repository."),
            ["React", "TypeScript", "FastAPI", "Leaflet", "Firebase"],
            [("https://pericena.github.io/AgroClimaDecide/", "bx-link-external", "Demo"), (GH + "Pericena/AgroClimaDecide", "bxl-github", "GitHub")]),
    project("shoe", "Shoe Counter AI", "ai web", None, "bx-camera",
            ("Gestión de una tienda de calzado con conteo por visión por computadora.", "Shoe store management with computer-vision counting."),
            ("Contar y controlar inventario a mano es lento y propenso a errores.", "Counting and tracking stock by hand is slow and error-prone."),
            [("Detección de zapatos en fotos o cámara con revisión humana.", "Shoe detection from photos or camera with human review."),
             ("Inventario por modelo, talla y color con movimientos inmutables.", "Stock by model, size and color with immutable movements."),
             ("Sesión segura, hash scrypt, CSRF y bloqueo por intentos.", "Secure sessions, scrypt hashing, CSRF and lockout.")],
            ("Autor, único contribuidor del repositorio.", "Author and sole contributor of the repository."),
            ["Python", "Flask", "PostgreSQL", "YOLO", "Docker"],
            [(GH + "Pericena/shoe_counter_ai", "bxl-github", "GitHub")]),
    project("zerowidth", "zero-width.io", "security web", "img/zerowidth.jpg", "bx-hide",
            ("Esteganografía con caracteres invisibles.", "Steganography with invisible characters."),
            ("Entender cómo se puede ocultar información en un texto aparentemente normal.", "Understanding how data can hide in normal-looking text."),
            [("Cifrar y descifrar mensajes dentro de texto público.", "Encode and decode messages inside public text."),
             ("Todo funciona en el navegador.", "Runs in the browser.")],
            ("Autor, único contribuidor del repositorio.", "Author and sole contributor of the repository."),
            ["React", "TypeScript", "Tailwind CSS"],
            [("https://pericena.github.io/zero-width.io/public/", "bx-link-external", "Demo"), (GH + "Pericena/zero-width.io", "bxl-github", "GitHub")]),
    project("spaceapps", "NASA Space Apps Santa Cruz", "web", "img/spaceapps.jpg", "bx-rocket",
            ("Plataforma del hackathon NASA Space Apps en Santa Cruz.", "Platform for the NASA Space Apps hackathon in Santa Cruz."),
            ("Reunir inscripciones, mentores y eventos del hackathon.", "Bringing together sign-ups, mentors and hackathon events."),
            [("Sitio con eventos, mentores y credenciales.", "Site with events, mentors and credentials.")],
            ("Local Lead del evento desde 2024.", "Local Lead of the event since 2024."),
            ["TypeScript", "Firebase"],
            [("https://spaceappssantacruz.web.app/", "bx-link-external", "Demo")]),
    project("cripto", "CriptoConferencia", "web web3", "img/cripto.jpg", "bx-calendar-event",
            ("Plataforma para conferencias de blockchain y criptomonedas.", "Platform for blockchain and cryptocurrency conferences."),
            ("Publicar agenda, ponentes y entradas de un evento.", "Publishing the agenda, speakers and tickets of an event."),
            [("Cronograma, ponentes, organizadores y venta de entradas.", "Schedule, speakers, organizers and ticketing.")],
            ("Proyecto web de mi portafolio.", "Web project from my portfolio."),
            ["JavaScript"],
            [("https://criptoconferencia.net/", "bx-link-external", "Demo")]),
]

# (fecha, imagen, url, titulo es, titulo en)
POSTS = [
    ("2026-09-28", PROJECTS[4]["image"], BLOG + "2026/09/build-stellar-elite-construyendo-y.html", "RWA Launchpad en Stellar Testnet", "RWA Launchpad on Stellar Testnet"),
    ("2026-09-22", BIMG + "b/R29vZ2xl/AVvXsEhTZ5WNSGA4vZLSrJ6neR8mTRbggR9ohhzsor8kFuqDBaMbCTAfX09dIThrnd2njY74lm2Dz01SL5tJYL7F4hFjXGZUa0hSudZ6frM0aRAUgi-jpEwMFa81-0qLuevMhoH8UNxBwugMWkfss263aKoqdr0flU9lfqGBq07AxojcjOrGPKF0RgllOswePug/s1600/880b9787-8dd1-4cc0-88bf-b6573c7f70ed.png", BLOG + "2026/09/build-stellar-elite-event-pass-en.html", "Event Pass en Stellar: de la idea a Testnet", "Event Pass on Stellar: from idea to Testnet"),
    ("2026-09-05", BIMG + "a/AVvXsEg-C3BH6hWyPr57ANM7k4RUoYwEBprxG2n6XfYb9PfroQJa2QmeDbEXpIZcSQLgxBJ-WoGyVJPlf2uEd2mQ4uZXAR2k4KPGoUu63fcOJ1wxzh_o7rWygT7AcZN23DfBzX7NztpuqvQA5-eb767ZXdHU59zh8f-KjAS8u_XiCTrdGK3YxAcr6woPS91QV74=s1600", BLOG + "2026/09/evento-buildathon-cursor-bolivia-2026.html", "Buildathon Cursor, Bolivia 2026", "Cursor Buildathon, Bolivia 2026"),
    ("2026-09-02", BIMG + "a/AVvXsEgk7kbLmkdc3X09MSOo1phbUoaD3gNaymEjSRE4tctGCoVnb83SeoVFxzfdYkNRtTcs4WlacLTkddhA8Hcsh7DnkHcvr65tAwW2SupmG1Aqyd38Ia5uzjfbsaIGm3v1O6DLMCk23Dh98orVSR2t7AJUOp0jKSF62D8bp5j8SFk6Ap6Z6D8zDtSUwxR6NnU=s1600", BLOG + "2026/09/de-cero-root-mi-primer-laboratorio-en.html", "De cero a root: mi primer lab en Hack The Box", "From zero to root: my first Hack The Box lab"),
    ("2026-06-07", BIMG + "a/AVvXsEhldDI1kMfBkIWldElOpjD2AZayidNiWvfIV8o6684NZXIn6FCEc9B8phYaWMKbhMfiRuDQuVHTIDk6DWy0nIJvJpwKS82XT5s7HgzRdq4KiMFANXFYA9HoRthZ7WBuLhhMTnqhklVp2If5YqhNfL2RrwoRoamIO-32RvvFHQ5g6Bsk_K-Tsd2QgEol_ZM=s16000", BLOG + "2026/06/holehe-con-interfaz-web-potenciando.html", "Holehe con interfaz web", "Holehe with a web interface"),
    ("2026-01-14", BIMG + "a/AVvXsEgVDdat0IK0xt8gE6I15X6vKdX-RLyQlaG8d4eMo2hrkO3NCSUrLO1xcSPGma-V5xD6pNq3EyO1waiZtRaUJ377TizdDPYpRQhj5S27XX_Pltobw820p_mFmXtjCPAixwcD2tcdqnYvpZMStdcHNdJvSrJISAQfV4SGpO5ntbZEfpDfF847u1_U9RdIMRw=s16000", BLOG + "2026/01/demostracion-de-analisis-de-buckets.html", "Análisis de buckets públicos de AWS S3", "Analyzing public AWS S3 buckets"),
    ("2025-02-21", BIMG + "b/R29vZ2xl/AVvXsEjUthqBnpZE5KDSxEonfNXPVmAdrfQxhQsnfifwbCPMbH5RmkSWbbF3BIelNZ2lOhaqYE-ga0kCJeiMCEv5cj3b2quK6ZG6GY3pY_aiL_OFM0_7taxG6Eev9EsogG4-i8x6WaF06lH30zTAeX6lKokW9GoK1F3681XR16xuXO-IfO5rE0auCxHZj5RnW0g/s16000/ctf-2024.png", BLOG + "2025/02/extrayendo-una-bandera-desde-una-imagen.html", "CTF AGETIC: una bandera dentro de una imagen", "AGETIC CTF: a flag inside an image"),
    ("2025-01-11", BIMG + "a/AVvXsEhN8BQFRJUGvvyp2VCn5GF1AEg7XUJGDviZD3ZL64KwZD0nnClKzVX4b3LIOHQIHKPDwHRKUMHBncW83Xnt_j3A-zewPWqdC_6mUFU1i2n5iWoY3LMcPHQjy_yUjwmIfyQmsM2W0oTBPkIazuH3roKKrImIAWTykB-Apy45X19GYl3e2OjFOckbIJa4QAw=s16000", BLOG + "2025/01/portscanner-explorando-la-seguridad-con.html", "PortScanner: seguridad con IA y análisis de puertos", "PortScanner: AI-powered port analysis"),
]

AWS_POSTS = [
    ("Semana 3", "Week 3", "Construyendo mi laboratorio de Cloud Security", "Building my Cloud Security lab", "3K5rnbhwmJEiqg0trPPNp3Q90cG_p/ejercicio-semana-3-construyendo-mi-laboratorio-de-cloud-security-en-aws"),
    ("Semana 2", "Week 2", "¿Mi servidor está seguro? Primeros pasos de Cloud Security", "Is my server secure? First steps in Cloud Security", "3K5muxpjM2yvvjJ1ixQuW3A4K2V_p/ejercicio-semana-2-tarea-1-mi-servidor-esta-seguro-primeros-pasos-de-cloud-security-en-aws"),
    ("Semana 1", "Week 1", "De mi celular a producción con AWS", "From my phone to production with AWS", "3K5eRzsKaTmGqnrz9Z6ihMzSfvW_p/ejercicio-semana-1-de-mi-celular-a-produccion-con-aws"),
    ("Semana 4", "Week 4", "De aprender a compartir: mi camino con AWS", "From learning to sharing: my AWS journey", "3K5wSJflp4Fa1TwIeIB8ln0Jd9G_p/semana-4-de-aprender-a-compartir-mi-camino-con-aws-y-cloud-security"),
    ("Semana 0", "Week 0", "Mi punto de partida con AWS", "My starting point with AWS", "3ImETfWqEnyRyGiApuBQXUWABrm_p/ejercicio-semana-0-mi-punto-de-partida-con-aws"),
]

AWARDS = [
    ("2026", 1, "Hack Royale: The Ultimate AI CTF", "Ciberseguridad e IA", "Cybersecurity and AI"),
    ("2026", 1, "Buildathon Cursor Wallbit", "Agente de IA para criptomonedas", "AI agent for crypto"),
    ("2026", 2, "Hackathon Ethereum Lima", "OtterPot", "OtterPot"),
    ("2026", 3, "Hackathon Ethereum Bolivia", "ZIP-0 · bounty Avalanche", "ZIP-0 · Avalanche bounty"),
    ("2023", 1, "Hackathon UPB", "VR Space Mission", "VR Space Mission"),
    ("2023", 3, "HackXperience UNIFRANZ", "SysFusion", "SysFusion"),
    ("2021", 2, "Girl Power GP4Tech", "C-Safe, protección de datos", "C-Safe, data protection"),
    ("2021", 3, "IdentiHack Argentina", "Ci-Vi, identidad digital", "Ci-Vi, digital identity"),
]

CERTS = [
    ("Google Cloud Cybersecurity Certificate", "Google", 2026), ("Google SecOps Foundation", "Arki1", 2026),
    ("Introduction to Security Principles in Cloud Computing", "Google", 2026), ("Google Cloud Computing Foundations", "Google", 2026),
    ("IA Ofensiva/Defensiva", "C1b3rWall", 2026), ("Introducción a la Seguridad Cibernética", "Cisco Networking Academy", 2026),
    ("Educador Certificado de Gemini", "Google for Education", 2026), ("Cybersecurity Fundamentals", "IBM", 2025),
    ("Autopsy Basics and Hands On Forensics", "BasisTech", 2022),
]

COMMUNITY = [
    ("bx-terminal", "FICCTHack", "Fundador y coordinador", "Founder and coordinator", "2024 →"),
    ("bxl-aws", "AWS Security User Group Bolivia", "Local Lead", "Local Lead", "2026"),
    ("bx-rocket", "NASA Space Apps Challenge", "Local Lead", "Local Lead", "2024 →"),
    ("bx-book-reader", "Nos Gusta La Ciencia", "Mentor de desarrollo web", "Web development mentor", "2021 →"),
    ("bx-cube", "Avalanche Team1", "Embajador", "Ambassador", "2026"),
    ("bx-star", "Stellar", "Embajador", "Ambassador", "2026"),
    ("bxl-google", "GDG Santa Cruz", "Desarrollador web", "Web developer", "2023 – 2026"),
    ("bx-donate-heart", "Ethereum Bolivia", "Voluntario", "Volunteer", "2024 – 2026"),
    ("bxl-microsoft", "Microsoft Group Santa Cruz", "Voluntario", "Volunteer", "2026"),
]

SKILLS = [
    ("bx-shield-quarter", "Defensive Security & SecOps", ["SOC", "Incident analysis", "Vulnerability management", "Wireshark"]),
    ("bx-bug", "Application, Web & API Security", ["Burp Suite", "OWASP ZAP", "SQLmap", "Nikto", "Nmap"]),
    ("bx-cloud", "Cloud Security & DevSecOps", ["AWS", "Google Cloud", "Docker", "CI/CD", "Linux"]),
    ("bx-check-shield", "GRC & Risk", ["SOX", "NIST CSF", "BIA", "Audit"]),
    ("bx-code-alt", "Development & Automation", ["Python", "TypeScript", "PowerShell", "Flask", "PHP", "C#"]),
    ("bx-cube-alt", "Blockchain & Web3", ["Stellar", "Soroban", "Solidity", "Arbitrum", "Avalanche"]),
]


def media(p):
    if p["image"]:
        return f'<img src="{p["image"]}" alt="{escape(p["title"])}" loading="lazy">'
    return f'<div class="placeholder">{bx(p["icon"])}</div>'


def chips(items):
    return "".join(f"<li>{escape(x)}</li>" for x in items)


def heading(icon, es, en):
    return f'<h2 class="reveal">{bx(icon)} {t(es, en)}</h2>'


def project_card(p):
    badge = f'<span class="award">{bx("bx-trophy")} {t(*p["badge"])}</span>' if p["badge"] else ""
    return (f'<article class="card project reveal" data-cats="{p["cats"]}">'
            f'<button type="button" data-open="m-{p["id"]}">'
            f'<figure>{media(p)}{badge}</figure>'
            f'<div class="body"><h3>{escape(p["title"])}</h3><p>{t(*p["summary"])}</p>'
            f'<ul class="chips">{chips(p["stack"][:3])}</ul>'
            f'<span class="more">{t("Ver detalle", "View details")} {bx("bx-right-arrow-alt")}</span></div></button></article>')


def project_modal(p):
    features = "".join(f"<li>{t(*f)}</li>" for f in p["features"])
    links = "".join(link(*x) for x in p["links"])
    badge = f'<p class="award inline">{bx("bx-trophy")} {t(*p["badge"])}</p>' if p["badge"] else ""
    return (f'<dialog id="m-{p["id"]}" aria-labelledby="h-{p["id"]}">'
            f'<button type="button" class="close" data-close aria-label="Close">{bx("bx-x")}</button>'
            f'<figure>{media(p)}</figure><div class="body"><h3 id="h-{p["id"]}">{escape(p["title"])}</h3>{badge}'
            f'<p>{t(*p["summary"])}</p><h4>{t("El problema", "The problem")}</h4><p>{t(*p["problem"])}</p>'
            f'<h4>{t("Qué incluye", "What it includes")}</h4><ul>{features}</ul>'
            f'<h4>{t("Mi contribución", "My contribution")}</h4><p>{t(*p["role"])}</p>'
            f'<ul class="chips">{chips(p["stack"])}</ul><div class="actions">{links}</div></div></dialog>')


def experience_item(period, es, en, company, metric, bullets, tags):
    big = f'<div class="metric"><b>{metric[0]}</b>{t(metric[1], metric[2])}</div>' if metric else ""
    items = "".join(f"<li>{t(*b)}</li>" for b in bullets)
    featured = " featured" if metric else ""
    return (f'<li class="reveal{featured}"><span class="period">{period}</span><div class="card">'
            f'<h3>{t(es, en)}</h3><p class="company">{bx("bx-buildings")} {escape(company)}</p>'
            f'{big}<ul>{items}</ul><ul class="chips">{chips(tags)}</ul></div></li>')


def build():
    social = "".join(
        f'<a href="{url}" target="_blank" rel="noopener" aria-label="{name}" title="{name}">{bx(icon)}</a>'
        for name, icon, url in SOCIAL)
    nav = "".join(f'<a href="#{i}">{t(es, en)}</a>' for i, es, en in [
        ("experience", "Experiencia", "Experience"), ("projects", "Proyectos", "Projects"),
        ("aws", "AWS", "AWS"), ("blog", "Blog", "Blog"), ("achievements", "Logros", "Awards"),
        ("community", "Comunidad", "Community"), ("contact", "Contacto", "Contact")])
    stats = "".join(
        f'<div class="card reveal"><b data-count="{n}">{n}</b><span>{t(es, en)}</span></div>'
        for n, es, en in [(35, "controles SOX revisados", "SOX controls reviewed"),
                          (len(AWARDS), "reconocimientos", "awards"),
                          (len(CERTS), "certificaciones y cursos", "certifications and courses"),
                          (94, "repositorios públicos", "public repositories")])
    skills = "".join(
        f'<div class="card reveal">{bx(icon)}<h3>{escape(name)}</h3><ul class="chips">{chips(items)}</ul></div>'
        for icon, name, items in SKILLS)
    filters = "".join(
        f'<button type="button" data-filter="{key}" aria-pressed="{"true" if key == "all" else "false"}">{t(es, en)}</button>'
        for key, es, en in FILTERS)
    posts = "".join(
        f'<a class="card post reveal" href="{url}" target="_blank" rel="noopener"><figure>'
        f'<img src="{img}" alt="" loading="lazy"></figure><div class="body"><time>{date}</time>'
        f'<h3>{t(es, en)}</h3></div></a>' for date, img, url, es, en in POSTS)
    aws_posts = "".join(
        f'<a class="row reveal" href="{AWS + slug}" target="_blank" rel="noopener"><span class="week">{t(w_es, w_en)}</span>'
        f'<span>{t(es, en)}</span>{bx("bx-link-external")}</a>' for w_es, w_en, es, en, slug in AWS_POSTS)
    place = {1: ("1.er lugar", "1st place"), 2: ("2.º lugar", "2nd place"), 3: ("3.er lugar", "3rd place")}
    awards = "".join(
        f'<div class="card reveal place-{pos}">{bx("bx-trophy" if pos == 1 else "bx-medal")}<div>'
        f'<b>{t(*place[pos])} · {year}</b><h3>{escape(name)}</h3><p>{t(es, en)}</p></div></div>'
        for year, pos, name, es, en in AWARDS)
    certs = "".join(
        f'<li class="reveal">{bx("bx-badge-check")}<span><b>{escape(name)}</b>{escape(issuer)} · {year}</span></li>'
        for name, issuer, year in CERTS)
    community = "".join(
        f'<div class="card reveal">{bx(icon)}<h3>{escape(name)}</h3><p>{t(es, en)} · {period}</p></div>'
        for icon, name, es, en, period in COMMUNITY)
    contact = "".join(link(url, icon, name) for name, icon, url in SOCIAL)
    desc = "Portafolio de Luishiño Pericena Choque: ciberseguridad, Cloud Security, Web3 y desarrollo."

    page = f'''<!doctype html>
<html lang="es" data-lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Luishiño Pericena · Cybersecurity Portfolio</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="Luishiño Pericena · Cybersecurity Portfolio">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://pericena.github.io/Pericena/img/luishino.jpg">
<link rel="stylesheet" href="https://unpkg.com/boxicons@2.1.4/css/boxicons.min.css">
<link rel="stylesheet" href="style.css">
<script src="app.js" defer></script>
</head>
<body>
<div class="progress" aria-hidden="true"></div>
<header class="top">
  <a class="logo" href="#home">{bx("bx-terminal")} pericena</a>
  <nav id="menu">{nav}</nav>
  <div class="tools">
    <button type="button" id="lang" aria-label="Cambiar idioma / Switch language">{bx("bx-globe")} <span lang="es">EN</span><span lang="en">ES</span></button>
    <button type="button" id="theme" aria-label="Tema / Theme">{bx("bx-adjust")}</button>
    <button type="button" id="burger" aria-label="Menu" aria-expanded="false" aria-controls="menu">{bx("bx-menu")}</button>
  </div>
</header>
<main>
<section id="home" class="hero">
  <div class="intro reveal">
    <p class="prompt">$ whoami</p>
    <h1>Luishiño Pericena <em>Choque</em></h1>
    <p class="role" data-roles-es="Especialista en Ciberseguridad|Application Security|Cloud Security y DevSecOps|Builder en Stellar y Web3" data-roles-en="Cybersecurity Specialist|Application Security|Cloud Security and DevSecOps|Stellar and Web3 Builder">{t("Especialista en Ciberseguridad", "Cybersecurity Specialist")}</p>
    <p class="lead">{t("Seguridad defensiva, análisis de riesgos y gestión de vulnerabilidades. También construyo en Web3 y comparto lo que aprendo.", "Defensive security, risk analysis and vulnerability management. I also build in Web3 and share what I learn.")}</p>
    <p class="place">{bx("bx-map")} Santa Cruz, Bolivia</p>
    <div class="actions"><a class="btn primary" href="#projects">{bx("bx-grid-alt")} {t("Ver proyectos", "View projects")}</a><a class="btn" href="#experience">{bx("bx-briefcase")} {t("Mi experiencia", "My experience")}</a></div>
    <div class="social">{social}</div>
  </div>
  <div class="photo reveal"><img src="img/luishino.jpg" width="480" height="600" alt="Luishiño Pericena en AWS Community Day Bolivia"><span>{bx("bxl-aws")} AWS Community Day Bolivia 2026</span></div>
</section>
<section class="stats">{stats}</section>
<section id="experience">{heading("bx-briefcase", "Experiencia profesional", "Professional experience")}
  <ol class="timeline">{"".join(experience_item(*x) for x in EXPERIENCE)}</ol>
</section>
<section id="skills">{heading("bx-chip", "Áreas de especialidad", "Areas of expertise")}<div class="grid">{skills}</div></section>
<section id="projects">{heading("bx-grid-alt", "Galería de proyectos", "Project gallery")}
  <div class="filters reveal">{filters}</div>
  <div class="gallery">{"".join(project_card(p) for p in PROJECTS)}</div>
</section>
<section id="aws">{heading("bxl-aws", "AWS Builder Center", "AWS Builder Center")}
  <p class="reveal">{t("Mi recorrido en el Bootcamp Creadores de Contenido Tech LATAM 2026 (@luishino).", "My journey in the Tech Content Creators Bootcamp LATAM 2026 (@luishino).")}</p>
  <div class="rows">{aws_posts}</div>
  <div class="actions reveal">{link("https://builder.aws.com/community/@luishino", "bxl-aws", t("Perfil", "Profile"))}{link(GH + "Pericena/aws_builder", "bxl-github", "aws_builder")}{link("https://youtube.com/shorts/IGdl1ywo50U", "bxl-youtube", "Video")}</div>
</section>
<section id="blog">{heading("bxl-blogger", "Desde mi blog", "From my blog")}<div class="gallery">{posts}</div>
  <div class="actions reveal">{link(BLOG, "bxl-blogger", t("Ver todo el blog", "Read the whole blog"))}</div>
</section>
<section id="achievements">{heading("bx-trophy", "Hackathons y reconocimientos", "Hackathons and awards")}<div class="grid">{awards}</div>
  <p class="reveal">{t("También: competencias Capture The Flag de AGETIC Bolivia (2021 – 2024).", "Also: AGETIC Bolivia Capture The Flag competitions (2021 – 2024).")}</p>
</section>
<section id="certifications">{heading("bx-certification", "Certificaciones y formación", "Certifications and education")}<ul class="certs">{certs}</ul>
  <p class="reveal">{bx("bx-book")} {t("Ingeniería de Sistemas, UAGRM (en curso) · Técnico, Instituto Domingo Savio (2021).", "Systems Engineering, UAGRM (in progress) · Technician, Instituto Domingo Savio (2021).")}</p>
</section>
<section id="community">{heading("bx-group", "Comunidad y liderazgo", "Community and leadership")}
  <figure class="banner reveal"><img src="img/aws-community-day.jpg" width="1200" height="900" alt="AWS Community Day Bolivia 2026" loading="lazy"><figcaption>AWS Community Day Bolivia · 2026</figcaption></figure>
  <div class="grid">{community}</div>
</section>
<section id="contact" class="contact">{heading("bx-envelope-open", "Conectemos", "Let's connect")}
  <p class="reveal">{t("¿Tienes una oportunidad o un proyecto? Escríbeme por LinkedIn.", "Have an opportunity or a project? Message me on LinkedIn.")}</p>
  <div class="actions reveal">{contact}</div>
</section>
</main>
<footer>© 2026 Luishiño Pericena Choque</footer>
<a class="to-top" href="#home" aria-label="Top">{bx("bx-up-arrow-alt")}</a>
{"".join(project_modal(p) for p in PROJECTS)}
</body>
</html>
'''
    (DOCS / "index.html").write_text(page, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    build()
