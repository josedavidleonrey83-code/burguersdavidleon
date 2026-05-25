<!DOCTYPE html>
<html lang="es" class="scroll-smooth">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>BURGUERS DAVID™ | The Future of Culinary Experience</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <script>
        tailwind.config = {
            theme: {
                extend: {
                    colors: {
                        cyberBlack: '#050505',
                        cyberDark: '#0d0d0d',
                        neonOrange: '#ff5722',
                        neonRed: '#e60026',
                        cyberGold: '#ffb300'
                    },
                    fontFamily: {
                        cyber: ['Orbitron', 'sans-serif'],
                        sans: ['Inter', 'sans-serif']
                    },
                    animation: {
                        'spin-slow': 'spin 20s linear infinite',
                    }
                }
            }
        }
    </script>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght=300;400;600&family=Orbitron:wght=500;700;900&display=swap" rel="stylesheet">
    <script src="https://unpkg.com/lucide@latest"></script>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.2/gsap.min.js"></script>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
    <style>
        body { background-color: #050505; overflow-x: hidden; }
        .glassmorphism {
            background: rgba(13, 13, 13, 0.75);
            backdrop-filter: blur(20px);
            -webkit-backdrop-filter: blur(20px);
            border: 1px solid rgba(255, 87, 34, 0.15);
        }
        .neon-glow-orange { box-shadow: 0 0 25px rgba(255, 87, 34, 0.4); }
        .neon-text-red { text-shadow: 0 0 10px rgba(230, 0, 38, 0.8), 0 0 30px rgba(230, 0, 38, 0.4); }
        .neon-text-orange { text-shadow: 0 0 15px rgba(255, 87, 34, 0.8); }
        .text-gradient {
            background: linear-gradient(135deg, #ff5722 0%, #e60026 50%, #ffb300 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        ::-webkit-scrollbar { width: 6px; }
        ::-webkit-scrollbar-track { background: #050505; }
        ::-webkit-scrollbar-thumb { background: #e60026; border-radius: 3px; }
    </style>
</head>
<body class="text-white font-sans antialiased selection:bg-neonRed selection:text-white">

    <!-- SPLASH PRELOADER -->
    <div id="preloader" class="fixed inset-0 bg-cyberBlack z-[9999] flex flex-col items-center justify-center font-cyber p-4">
        <div class="absolute inset-0 bg-[radial-gradient(circle_at_center,rgba(230,0,38,0.1)_0%,transparent_70%)]"></div>
        <div class="z-10 text-center space-y-6 max-w-md w-full">
            <div class="text-neonRed text-xs tracking-[0.3em] uppercase animate-pulse">// CYBERNETIC PRELOAD ENGINE //</div>
            <div class="h-[2px] w-full bg-white/10 relative overflow-hidden rounded-full">
                <div id="progress-bar" class="absolute top-0 left-0 h-full w-0 bg-gradient-to-r from-neonRed to-neonOrange transition-all duration-100 ease-out"></div>
            </div>
            <div class="flex justify-between text-white/40 text-[10px] tracking-widest uppercase">
                <span id="loading-status">CREATING QUANTUM REACTION CORE...</span>
                <span id="loading-percentage">0%</span>
            </div>
        </div>
    </div>

    <!-- TOAST NOTIFICATION CORNER -->
    <div id="toast-container" class="fixed top-24 right-4 z-[99] flex flex-col gap-2 pointer-events-none"></div>

    <!-- BACKGROUND SYSTEM DATA STREAMS -->
    <div class="hidden lg:flex fixed left-6 bottom-12 z-40 flex-col gap-2 font-cyber text-[10px] text-gray-500 tracking-widest pointer-events-none" id="sys-status">
        <div>SYS.STATUS: <span class="text-green-500 animate-pulse">ONLINE</span></div>
        <div>MESH ENGINE: QUANTUM DOME REALTIME RENDER</div>
        <div>CART ACTIVE MODULES: <span id="sys-cart-count" class="text-neonOrange">0</span></div>
    </div>

    <!-- HEADER SYSTEM -->
    <header class="fixed top-0 left-0 w-full z-50 px-4 lg:px-12 py-6 flex justify-between items-center bg-gradient-to-b from-cyberBlack via-transparent to-transparent" id="main-header">
        <div class="flex items-center gap-3 group cursor-pointer" onclick="window.scrollTo({top: 0, behavior: 'smooth'})">
            <div class="w-10 h-10 bg-gradient-to-tr from-neonRed to-neonOrange rounded-bl-xl rounded-tr-xl flex items-center justify-center neon-glow-orange transition-transform duration-500 group-hover:rotate-180">
                <i data-lucide="flame" class="w-6 h-6 text-white"></i>
            </div>
            <span class="font-cyber text-xl tracking-widest font-black uppercase">BURGUERS <span class="neon-text-orange text-neonOrange">DAVID™</span></span>
        </div>
        <nav class="hidden md:flex items-center gap-8 font-cyber text-xs tracking-widest text-gray-400">
            <a href="#hero" class="hover:text-neonOrange transition-colors"><span class="text-neonRed">//</span> HOME</a>
            <a href="#menu" class="hover:text-neonOrange transition-colors"><span class="text-neonRed">//</span> PROTOCOL MENU</a>
            <a href="#story" class="hover:text-neonOrange transition-colors"><span class="text-neonRed">//</span> DAVID'S LEGACY</a>
            <a href="#contacto" class="hover:text-neonOrange transition-colors"><span class="text-neonRed">//</span> MATRIX NODE</a>
        </nav>
        <div class="flex items-center gap-4">
            <!-- SHOPPING CART TRIGGER -->
            <button onclick="toggleCart()" class="relative glassmorphism p-2.5 rounded-lg text-white hover:text-neonOrange transition-all duration-300 border border-white/10">
                <i data-lucide="shopping-cart" class="w-5 h-5"></i>
                <span id="cart-badge" class="absolute -top-1.5 -right-1.5 bg-neonRed text-white text-[10px] font-cyber px-1.5 py-0.5 rounded-full hidden">0</span>
            </button>
            <button class="glassmorphism px-5 py-2.5 rounded-lg font-cyber text-xs tracking-wider text-neonOrange border border-neonOrange/30 hover:bg-neonOrange hover:text-white transition-all duration-300 flex items-center gap-2">
                <i data-lucide="cpu" class="w-4 h-4"></i> CHEF DAVID AI
            </button>
        </div>
    </header>

    <!-- HERO SECTION WITH INTEGRATED QUANTUM DOME CANVAS -->
    <section id="hero" class="relative min-h-screen w-full flex items-center justify-center pt-24 overflow-hidden px-4">
        <!-- Fullscreen Three.js Mesh Domo Integration -->
        <canvas id="webgl-canvas" class="absolute inset-0 w-full h-full -z-10 pointer-events-auto"></canvas>

        <div class="max-w-7xl w-full grid grid-cols-1 lg:grid-cols-12 gap-8 items-center z-10 relative pointer-events-none">
            <div class="lg:col-span-6 flex flex-col justify-center text-center lg:text-left space-y-6 pointer-events-auto" id="hero-text">
                <div class="inline-flex items-center justify-center lg:justify-start gap-2 bg-neonRed/10 border border-neonRed/30 px-3 py-1 rounded-full w-max mx-auto lg:mx-0">
                    <span class="w-2 h-2 rounded-full bg-neonRed animate-ping"></span>
                    <span class="font-cyber text-[10px] tracking-widest text-neonRed uppercase font-bold">Next-Gen Gastronomy</span>
                </div>
                <h1 class="font-cyber text-4xl md:text-6xl xl:text-7xl font-black uppercase tracking-tighter leading-none">
                    THE FUTURE <br> OF <span class="text-gradient font-black relative drop-shadow-2xl">BURGER ART.</span>
                </h1>
                <p class="text-gray-400 text-sm md:text-base max-w-lg mx-auto lg:mx-0 font-light tracking-wide leading-relaxed">
                    Engineered for obsession. Una interfaz interactiva diseñada para mutar tus deseos gastronómicos a través de cultura urbana premium y lujo ciberpunk. Mueve el cursor por la matriz para interactuar con el Domo de Datos.
                </p>
                <div class="flex flex-wrap items-center justify-center lg:justify-start gap-4 pt-4">
                    <a href="#menu" class="px-8 py-4 bg-gradient-to-r from-neonRed to-neonOrange font-cyber text-xs tracking-widest font-bold uppercase rounded-none neon-glow-orange transform hover:scale-105 transition-all duration-300">
                        Explorar Menú
                    </a>
                    <button onclick="openConfiguratorModal()" class="glassmorphism px-8 py-4 font-cyber text-xs tracking-widest font-bold uppercase hover:bg-white/5 transition-all duration-300 border border-white/10 text-neonOrange">
                        Configurar Matriz
                    </button>
                </div>
            </div>

            <!-- QUANTUM DIAGNOSTICS ORBITAL DATA INTERACTION OVERLAY -->
            <div class="lg:col-span-6 h-[400px] lg:h-[550px] relative w-full flex flex-col justify-end items-end p-6">
                <div class="font-cyber text-[10px] tracking-widest text-neonOrange border-r-2 border-neonOrange pr-3 text-right pointer-events-auto bg-black/40 p-3 rounded backdrop-blur-sm border border-white/5">
                    QUANTUM_DATA_DOME_ACTIVE<br>
                    <span class="text-white/60">INFERNO CORE: MULTI-DIRECTIONAL INTERACTION</span><br>
                    <span class="text-white/30 text-[9px]">ORBITAL RAD: 920 KCAL // SHIELD: MAXIMUM</span>
                </div>
            </div>
        </div>
    </section>

    <!-- CORE MENU ARCHITECTURE -->
    <section id="menu" class="py-32 px-4 relative max-w-7xl mx-auto z-10">
        <div class="text-center mb-24 space-y-4">
            <span class="font-cyber text-xs tracking-widest text-neonOrange block">// CORE ARCHITECTURE</span>
            <h2 class="font-cyber text-4xl md:text-6xl font-black uppercase tracking-tight">CYBERPUNK GOURMET <span class="neon-text-red text-neonRed">MENU</span></h2>
            <div class="w-24 h-1 bg-gradient-to-r from-neonRed to-neonOrange mx-auto mt-4"></div>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8">
            <!-- Product Card 1 -->
            <div class="glassmorphism p-6 relative group overflow-hidden flex flex-col justify-between transition-all duration-500 hover:border-neonRed/60 hover:-translate-y-2">
                <div>
                    <div class="w-full h-48 bg-cyberDark relative overflow-hidden rounded-lg mb-6 border border-white/5">
                        <div class="absolute inset-0 bg-cover bg-center mix-blend-screen opacity-80 transition-transform duration-700 group-hover:scale-110" style="background-image: url('https://images.unsplash.com/photo-1568901346375-23c9450c58cd?auto=format&fit=crop&w=600&q=80');"></div>
                        <span class="absolute top-3 left-3 font-cyber text-[9px] bg-neonRed px-2 py-0.5 tracking-wider">LEVEL_01</span>
                    </div>
                    <h3 class="font-cyber text-xl font-bold uppercase tracking-wide">INFERNO KING</h3>
                    <p class="font-cyber text-neonOrange text-sm mt-1 mb-4">$24.99</p>
                    <div class="text-[10px] font-cyber text-gray-500 tracking-wider mb-2">STOCK STATUS: <span class="text-green-400 font-bold">12 DISPONIBLES</span></div>
                </div>
                <div class="grid grid-cols-2 gap-2 mt-4">
                    <button onclick="openInspectModal('Inferno King', 24.99, 'LEVEL_01', 'Fusión nuclear de habanero ahumado, doble smash beef premium, queso cheddar inyectado en matriz térmica y aros crujientes de cebolla cibernética.')" class="py-3 bg-white/5 border border-white/10 font-cyber text-[10px] tracking-widest uppercase hover:bg-white/10 transition-all duration-300">DETALLES</button>
                    <button onclick="quickAddToCart('prod-1', 'Inferno King', 24.99)" class="py-3 bg-gradient-to-r from-neonRed to-neonOrange font-cyber text-[10px] tracking-widest uppercase font-bold transition-all duration-300">COMPRAR</button>
                </div>
            </div>

            <!-- Product Card 2 -->
            <div class="glassmorphism p-6 relative group overflow-hidden flex flex-col justify-between transition-all duration-500 hover:border-neonOrange/60 hover:-translate-y-2">
                <div>
                    <div class="w-full h-48 bg-cyberDark relative overflow-hidden rounded-lg mb-6 border border-white/5">
                        <div class="absolute inset-0 bg-cover bg-center mix-blend-screen opacity-80 transition-transform duration-700 group-hover:scale-110" style="background-image: url('https://images.unsplash.com/photo-1550547660-d9450f859349?auto=format&fit=crop&w=600&q=80');"></div>
                        <span class="absolute top-3 left-3 font-cyber text-[9px] bg-neonOrange px-2 py-0.5 tracking-wider">LEVEL_02</span>
                    </div>
                    <h3 class="font-cyber text-xl font-bold uppercase tracking-wide">TOKYO SMASH</h3>
                    <p class="font-cyber text-neonOrange text-sm mt-1 mb-4">$21.99</p>
                    <div class="text-[10px] font-cyber text-gray-500 tracking-wider mb-2">STOCK STATUS: <span class="text-green-400 font-bold">8 DISPONIBLES</span></div>
                </div>
                <div class="grid grid-cols-2 gap-2 mt-4">
                    <button onclick="openInspectModal('Tokyo Smash', 21.99, 'LEVEL_02', 'Línea de sabor inspirada en Neo-Tokyo. Teriyaki glaseado al vacío, hongo shiitake caramelizado, mayonesa de wasabi molecular y algas nori crujientes.')" class="py-3 bg-white/5 border border-white/10 font-cyber text-[10px] tracking-widest uppercase hover:bg-white/10 transition-all duration-300">DETALLES</button>
                    <button onclick="quickAddToCart('prod-2', 'Tokyo Smash', 21.99)" class="py-3 bg-gradient-to-r from-neonRed to-neonOrange font-cyber text-[10px] tracking-widest uppercase font-bold transition-all duration-300">COMPRAR</button>
                </div>
            </div>

            <!-- Product Card 3 -->
            <div class="glassmorphism p-6 relative group overflow-hidden flex flex-col justify-between transition-all duration-500 hover:border-cyberGold/60 hover:-translate-y-2">
                <div>
                    <div class="w-full h-48 bg-cyberDark relative overflow-hidden rounded-lg mb-6 border border-white/5">
                        <div class="absolute inset-0 bg-cover bg-center mix-blend-screen opacity-80 transition-transform duration-700 group-hover:scale-110" style="background-image: url('https://images.unsplash.com/photo-1586190848861-99aa4a171e90?auto=format&fit=crop&w=600&q=80');"></div>
                        <span class="absolute top-3 left-3 font-cyber text-[9px] bg-cyberGold text-black px-2 py-0.5 tracking-wider font-bold">PREMIUM_X</span>
                    </div>
                    <h3 class="font-cyber text-xl font-bold uppercase tracking-wide">BLACK TRUFFLE X</h3>
                    <p class="font-cyber text-cyberGold text-sm mt-1 mb-4">$32.99</p>
                    <div class="text-[10px] font-cyber text-gray-500 tracking-wider mb-2">STOCK STATUS: <span class="text-amber-500 font-bold">3 DISPONIBLES</span></div>
                </div>
                <div class="grid grid-cols-2 gap-2 mt-4">
                    <button onclick="openInspectModal('Black Truffle X', 32.99, 'PREMIUM_X', 'Lujo gastronómico absoluto: Doble lomo seleccionado artesanalmente, láminas de trufa negra fresca importada, queso gruyère fundido y emulsión dorada de hongos silvestres.')" class="py-3 bg-white/5 border border-white/10 font-cyber text-[10px] tracking-widest uppercase hover:bg-white/10 transition-all duration-300">DETALLES</button>
                    <button onclick="quickAddToCart('prod-3', 'Black Truffle X', 32.99)" class="py-3 bg-gradient-to-r from-neonRed to-neonOrange font-cyber text-[10px] tracking-widest uppercase font-bold transition-all duration-300">COMPRAR</button>
                </div>
            </div>

            <!-- Product Card 4 -->
            <div class="glassmorphism p-6 relative group overflow-hidden flex flex-col justify-between transition-all duration-500 hover:border-neonRed/60 hover:-translate-y-2">
                <div>
                    <div class="w-full h-48 bg-cyberDark relative overflow-hidden rounded-lg mb-6 border border-white/5">
                        <div class="absolute inset-0 bg-cover bg-center mix-blend-screen opacity-80 transition-transform duration-700 group-hover:scale-110" style="background-image: url('https://images.unsplash.com/photo-1521305916504-4a1121188589?auto=format&fit=crop&w=600&q=80');"></div>
                        <span class="absolute top-3 left-3 font-cyber text-[9px] bg-neonRed px-2 py-0.5 tracking-wider">LEVEL_04</span>
                    </div>
                    <h3 class="font-cyber text-xl font-bold uppercase tracking-wide">CYBER BBQ</h3>
                    <p class="font-cyber text-neonOrange text-sm mt-1 mb-4">$27.99</p>
                    <div class="text-[10px] font-cyber text-gray-500 tracking-wider mb-2">STOCK STATUS: <span class="text-red-500 font-bold animate-pulse">SÍNTESIS AGOTADA</span></div>
                </div>
                <div class="grid grid-cols-2 gap-2 mt-4">
                    <button onclick="openInspectModal('Cyber BBQ', 27.99, 'LEVEL_04', 'Lamentablemente los servidores de síntesis proteica de barbacoa ahumada artesanal con bourbon se encuentran saturados.')" class="py-3 bg-white/5 border border-white/10 font-cyber text-[10px] tracking-widest uppercase hover:bg-white/10 transition-all duration-300">DETALLES</button>
                    <button class="py-3 bg-white/10 border border-white/10 text-gray-500 font-cyber text-[10px] tracking-widest uppercase cursor-not-allowed" disabled>AGOTADO</button>
                </div>
            </div>
        </div>
    </section>

    <!-- OMNIVERSE DYNAMIC CONFIGURATOR MODAL (MATRIZ CONFIG) -->
    <div id="configurator-modal" class="fixed inset-0 bg-black/95 backdrop-blur-md z-50 hidden items-center justify-center p-4 overflow-y-auto">
        <div class="glassmorphism p-6 md:p-8 max-w-2xl w-full border-neonOrange/40 relative">
            <button onclick="closeConfiguratorModal()" class="absolute top-4 right-4 text-gray-400 hover:text-neonRed"><i data-lucide="x" class="w-5 h-5"></i></button>

            <h3 class="font-cyber text-xl font-bold text-gradient uppercase tracking-widest mb-6">// CHOOSE YOUR ORDER MATRIX</h3>

            <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
                <div class="space-y-4">
                    <div>
                        <label class="block font-cyber text-[10px] text-gray-400 mb-2">1. SELECCIONAR NÚCLEO BASE</label>
                        <select id="config-product" onchange="calculateOrderTotal()" class="w-full bg-cyberBlack border border-white/10 rounded px-3 py-2 text-xs text-white focus:outline-none focus:border-neonOrange font-cyber">
                            <option value="24.99" data-id="prod-1" data-name="Inferno King">INFERNO KING - $24.99</option>
                            <option value="21.99" data-id="prod-2" data-name="Tokyo Smash">TOKYO SMASH - $21.99</option>
                            <option value="32.99" data-id="prod-3" data-name="Black Truffle X">BLACK TRUFFLE X - $32.99</option>
                        </select>
                    </div>
                    <div>
                        <label class="block font-cyber text-[10px] text-gray-400 mb-2">2. ARQUITECTURA DE ORDEN</label>
                        <div class="grid grid-cols-2 gap-2">
                            <button id="mode-single" onclick="setOrderMode('single')" class="py-2 text-xs font-cyber border bg-neonOrange text-white border-neonOrange">INDIVIDUAL</button>
                            <button id="mode-combo" onclick="setOrderMode('combo')" class="py-2 text-xs font-cyber border border-white/10 text-gray-400 bg-white/5 hover:bg-white/10">COMBO (+ $5.00)</button>
                        </div>
                    </div>
                </div>

                <div class="bg-cyberDark/50 p-4 border border-white/5 rounded flex flex-col justify-between">
                    <div>
                        <span class="font-cyber text-[10px] text-neonOrange block mb-2">// DIAGNÓSTICO DE CARGA</span>
                        <div class="text-xs space-y-1 text-gray-400 font-mono">
                            <div class="flex justify-between"><span>BASE:</span><span id="diag-base" class="text-white">$24.99</span></div>
                            <div class="flex justify-between"><span>UPGRADE COMBO:</span><span id="diag-upgrade" class="text-white">$0.00</span></div>
                        </div>
                    </div>
                    <div class="border-t border-white/10 pt-4 mt-4">
                        <div class="flex justify-between items-baseline mb-4">
                            <span class="font-cyber text-xs text-gray-400">TOTAL NETO:</span>
                            <span id="config-total" class="font-cyber text-2xl font-black text-white">$24.99</span>
                        </div>
                        <button onclick="addConfiguredToCart()" class="w-full py-4 bg-gradient-to-r from-neonRed to-neonOrange font-cyber text-xs tracking-widest font-bold uppercase text-white hover:opacity-90 transition-all shadow-lg neon-glow-orange flex items-center justify-center gap-2">
                            <i data-lucide="plus-circle" class="w-4 h-4"></i> AÑADIR A LA ORDEN
                        </button>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <!-- DYNAMIC SHOPPING CART PANEL -->
    <div id="cart-panel" class="fixed top-0 right-0 w-full sm:w-[450px] h-full glassmorphism z-[100] transform translate-x-full transition-transform duration-500 ease-in-out p-6 flex flex-col justify-between border-l border-neonOrange/30 shadow-2xl">
        <div class="flex flex-col h-full">
            <div class="flex items-center justify-between border-b border-white/10 pb-4 mb-4">
                <div class="flex items-center gap-3">
                    <i data-lucide="shopping-bag" class="text-neonOrange w-5 h-5"></i>
                    <h3 class="font-cyber text-sm tracking-widest font-black text-white">CURRENT ORDER MATRIX</h3>
                </div>
                <button onclick="toggleCart()" class="text-gray-400 hover:text-neonRed"><i data-lucide="x" class="w-6 h-6"></i></button>
            </div>

            <!-- Cart list scroll container -->
            <div id="cart-items-container" class="flex-1 overflow-y-auto pr-2 space-y-4 my-2">
                <!-- Inyectado dinámicamente -->
            </div>

            <!-- Cart Footer Area -->
            <div class="border-t border-white/10 pt-4 mt-4 bg-cyberDark/20 p-4 rounded">
                <div class="flex justify-between items-center mb-4 font-cyber">
                    <span class="text-xs text-gray-400">TOTAL ESTIMADO:</span>
                    <span id="cart-total-price" class="text-xl font-black text-gradient">$0.00</span>
                </div>
                <button onclick="openGatewayModal()" id="btn-checkout-main" class="w-full py-4 bg-gradient-to-r from-neonRed to-neonOrange font-cyber text-xs tracking-widest font-bold uppercase text-white hover:opacity-90 transition-all flex items-center justify-center gap-2 neon-glow-orange">
                    PROCESAR TRANSFERENCIA GLOBAL
                </button>
            </div>
        </div>
    </div>

    <!-- BRAND STORY SECTION -->
    <section id="story" class="py-28 bg-cyberDark/40 px-4 relative z-10 border-t border-white/5">
        <div class="max-w-5xl mx-auto grid grid-cols-1 md:grid-cols-12 gap-12 items-center">
            <div class="md:col-span-5 relative">
                <div class="absolute -inset-1 bg-gradient-to-tr from-neonRed to-cyberGold rounded-xl blur opacity-30"></div>
                <div class="relative w-full h-80 bg-cyberBlack border border-white/10 rounded-xl overflow-hidden flex items-center justify-center">
                    <div class="absolute inset-0 bg-cover bg-center opacity-40 mix-blend-luminosity" style="background-image: url('https://images.unsplash.com/photo-1579871494447-9811cf80d66c?auto=format&fit=crop&w=600&q=80');"></div>
                    <div class="z-10 text-center font-cyber p-4">
                        <span class="text-[10px] tracking-widest text-cyberGold font-mono block mb-2">// BRAND ARCHITECT //</span>
                        <h4 class="text-2xl font-black tracking-tighter">DAVID R. GARCIA</h4>
                        <p class="text-[11px] text-gray-400 mt-2 font-mono">FOUNDER & GASTRONOMIC ENGINEER</p>
                    </div>
                </div>
            </div>
            <div class="md:col-span-7 space-y-6">
                <span class="font-cyber text-xs tracking-widest text-neonOrange block">// EST. 2026 / THE LEGACY</span>
                <h3 class="font-cyber text-3xl md:text-4xl font-black uppercase tracking-tight">NUESTRA HISTORIA: <br>EL SECRETO DE <span class="text-gradient">DAVID</span></h3>
                <p class="text-gray-300 font-light text-sm leading-relaxed tracking-wide">
                    Burguers David™ no nació en una cocina convencional; nació como un manifiesto disruptivo en el corazón del neo-distrito culinario. Fundada por David, la marca fusiona cortes moleculares de la más alta pureza con metodologías algorítmicas de sabor.
                </p>
                <blockquote>
                    <p class="border-l-2 border-neonRed pl-4 italic text-xs text-gray-400 font-mono">
                        "No diseñamos comida rápida. Sintetizamos obras maestras de ingeniería comestible para la era hiper-tecnológica."
                    </p>
                </blockquote>
            </div>
        </div>
    </section>

    <!-- NEW CONTACT NODE & MAP REALISM SECTION -->
    <section id="contacto" class="py-24 px-4 relative max-w-7xl mx-auto z-10 border-t border-white/5">
        <div class="grid grid-cols-1 lg:grid-cols-12 gap-12 items-stretch">
            <!-- Formulario de Contacto -->
            <div class="lg:col-span-6 glassmorphism p-8 flex flex-col justify-between">
                <div class="space-y-4">
                    <span class="font-cyber text-[10px] text-neonOrange tracking-widest block">// CONNECT CORE NODE</span>
                    <h3 class="font-cyber text-2xl font-black uppercase tracking-wider">ESTABLECER COMUNICACIÓN</h3>
                    <form class="space-y-4 pt-4" onsubmit="event.preventDefault(); showToast('MENSAJE TRANSMITIDO CON ÉXITO', 'success');">
                        <div>
                            <label class="block font-cyber text-[9px] text-gray-400 mb-1">ID / NOMBRE OPERADOR</label>
                            <input type="text" required class="w-full bg-cyberBlack border border-white/10 rounded px-3 py-2 text-xs focus:outline-none focus:border-neonOrange font-mono" placeholder="Ej. NeonUser_X">
                        </div>
                        <div>
                            <label class="block font-cyber text-[9px] text-gray-400 mb-1">CANAL ENLACE (EMAIL)</label>
                            <input type="email" required class="w-full bg-cyberBlack border border-white/10 rounded px-3 py-2 text-xs focus:outline-none focus:border-neonOrange font-mono" placeholder="user@matrix.com">
                        </div>
                        <div>
                            <label class="block font-cyber text-[9px] text-gray-400 mb-1">MENSAJE ENCRIPTADO</label>
                            <textarea rows="3" required class="w-full bg-cyberBlack border border-white/10 rounded px-3 py-2 text-xs focus:outline-none focus:border-neonOrange font-mono" placeholder="Escribe tu consulta sobre catering premium..."></textarea>
                        </div>
                        <button type="submit" class="w-full py-3 bg-white/5 border border-white/20 font-cyber text-xs font-bold uppercase tracking-widest text-white hover:bg-neonOrange hover:border-neonOrange transition-all duration-300">ENVIAR TRANSMISIÓN</button>
                    </form>
                </div>
                <div class="pt-6 border-t border-white/10 mt-6 flex flex-wrap gap-4 justify-between items-center text-xs">
                    <span class="font-mono text-gray-500">SECURE LINK SSL-V3</span>
                    <a href="https://wa.me/584241234567" target="_blank" class="flex items-center gap-2 text-green-400 font-cyber text-[11px] hover:underline">
                        <i data-lucide="message-square" class="w-4 h-4"></i> ENLACE DIRECTO WHATSAPP
                    </a>
                </div>
            </div>

            <!-- Mapa Estilizado Cyberpunk -->
            <div class="lg:col-span-6 glassmorphism overflow-hidden relative min-h-[350px] rounded-lg border-neonRed/20">
                <div class="absolute inset-0 bg-cyberBlack/80 mix-blend-color z-10 pointer-events-none"></div>
                <!-- Mapa embebido con filtro ciberpunk invertido oscuro oscuro -->
                <iframe
                    class="w-full h-full border-0 absolute inset-0 grayscale invert opacity-70 contrast-125"
                    src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3946.0123456789!2d-72.225!3d7.766!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x0%3A0x0!2zN8KwNDUnNTcuNiJOIDcywrAxMyczMC4wIlc!5e0!3m2!1ses!2sve!4v1716500000000!5m2!1ses!2sve"
                    allowfullscreen="" loading="lazy" referrerpolicy="no-referrer-when-downgrade">
                </iframe>
                <div class="absolute bottom-4 left-4 z-20 glassmorphism p-4 text-xs font-mono max-w-xs border border-neonOrange/30">
                    <div class="text-neonOrange font-cyber text-[10px] tracking-widest mb-1">// HQ DISTRITO CENTRAL</div>
                    <p class="text-gray-300">Av. Principal Quantum con Calle Cyber, Edificio David Core, San Cristóbal, Venezuela.</p>
                </div>
            </div>
        </div>
    </section>

    <!-- PRODUCT INSPECTOR MODAL -->
    <div id="inspect-modal" class="fixed inset-0 bg-black/90 backdrop-blur-md z-50 hidden items-center justify-center p-4">
        <div class="glassmorphism p-6 md:p-8 max-w-lg w-full relative border-neonOrange/40">
            <button onclick="closeInspectModal()" class="absolute top-4 right-4 text-gray-400 hover:text-neonRed"><i data-lucide="x" class="w-5 h-5"></i></button>
            <span id="inspect-tag" class="font-cyber text-[9px] bg-neonRed px-2 py-0.5 tracking-wider rounded">LEVEL_01</span>
            <h3 id="inspect-title" class="font-cyber text-2xl font-black mt-3 uppercase text-white">PROD TITLE</h3>
            <p id="inspect-price" class="text-neonOrange font-cyber font-bold text-sm my-2">$0.00</p>
            <p id="inspect-desc" class="text-gray-400 text-xs leading-relaxed font-sans border-t border-white/5 pt-3 mt-2">Description Matrix</p>
            <div class="mt-6">
                <button onclick="addInspectedToCart()" class="w-full py-3 bg-gradient-to-r from-neonRed to-neonOrange font-cyber text-xs tracking-widest font-bold uppercase text-white">SINTETIZAR E INYECTAR AL CARRITO</button>
            </div>
        </div>
    </div>

    <!-- CENTRAL DYNAMIC GATEWAY CHECKOUT MODAL (CON METODOS DE PAGO REALES) -->
    <div id="gateway-modal" class="fixed inset-0 bg-black/95 backdrop-blur-md z-[110] hidden items-center justify-center p-4">
        <div class="glassmorphism p-6 md:p-8 max-w-md w-full border-neonRed/40 relative">
            <button onclick="closeGatewayModal()" class="absolute top-4 right-4 text-gray-400 hover:text-neonRed"><i data-lucide="x" class="w-5 h-5"></i></button>

            <div class="text-center mb-6">
                <i data-lucide="shield-check" class="w-10 h-10 text-neonOrange mx-auto mb-2"></i>
                <h3 class="font-cyber text-lg font-black uppercase tracking-widest text-gradient">// SECURE GATEWAY CHECKOUT</h3>
                <p class="text-[11px] text-gray-400 font-mono mt-1">TOTAL TRANSACCIONAL CENTRALIZADO</p>
            </div>

            <!-- Resumen numérico final -->
            <div class="bg-cyberBlack p-4 border border-white/5 rounded mb-6 font-cyber text-sm flex justify-between items-center">
                <span class="text-gray-400 text-xs">MONTO TOTAL NETO A DEBITAR:</span>
                <span id="gateway-total-price" class="text-2xl font-black text-white animate-pulse">$0.00</span>
            </div>

            <!-- Tabs de métodos de pago -->
            <div class="space-y-4">
                <label class="block font-cyber text-[10px] text-gray-400">// SELECCIONA ARQUITECTURA DE PAGO</label>

                <div class="grid grid-cols-2 gap-2">
                    <!-- Tarjeta/Banco -->
                    <button onclick="selectPaymentTab('bank')" id="tab-bank" class="p-3 bg-white/5 border border-neonOrange text-white text-xs rounded font-cyber flex flex-col items-center justify-center gap-2 hover:bg-white/10 transition-all">
                        <svg class="w-12 h-6 fill-current text-white" viewBox="0 0 24 24"><path d="M22 4H2v16h20V4zm-2 14H4v-6h16v6zm0-8H4V6h16v4z"/></svg>
                        <span class="text-[9px] tracking-wider">CREDIT CARD</span>
                    </button>
                    <!-- PayPal -->
                    <button onclick="selectPaymentTab('paypal')" id="tab-paypal" class="p-3 bg-white/5 border border-white/10 text-gray-400 text-xs rounded font-cyber flex flex-col items-center justify-center gap-2 hover:bg-white/10 transition-all">
                        <svg class="w-12 h-6" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V10l-6-6z"/><path d="M12 2v6h6"/></svg>
                        <span class="text-[9px] tracking-wider">PAYPAL NODE</span>
                    </button>
                </div>

                <!-- Detalles dinámicos según tab -->
                <div class="p-4 bg-cyberDark/60 border border-white/5 rounded text-xs space-y-3 font-mono">
                    <div id="payment-details-body">
                        <!-- Formulario simulación tarjeta por defecto -->
                        <div class="space-y-2">
                            <input type="text" class="w-full bg-cyberBlack border border-white/10 rounded px-3 py-1.5 text-xs text-white placeholder-gray-600 focus:outline-none" placeholder="CARD NUMBER: XXXX XXXX XXXX XXXX">
                            <div class="grid grid-cols-2 gap-2">
                                <input type="text" class="w-full bg-cyberBlack border border-white/10 rounded px-3 py-1.5 text-xs text-white placeholder-gray-600 focus:outline-none" placeholder="MM/YY">
                                <input type="text" class="w-full bg-cyberBlack border border-white/10 rounded px-3 py-1.5 text-xs text-white placeholder-gray-600 focus:outline-none" placeholder="CVV">
                            </div>
                        </div>
                    </div>
                </div>

                <!-- Botón de ejecución final con loader / spinner inyectado -->
                <button onclick="executeFinalPaymentProcess()" id="btn-final-pay" class="w-full py-4 bg-gradient-to-r from-neonRed to-neonOrange font-cyber text-xs tracking-widest font-bold uppercase text-white flex items-center justify-center gap-2 neon-glow-orange">
                    <span id="pay-btn-text">EJECUTAR PAGO SEGURO</span>
                </button>
            </div>
        </div>
    </div>

    <!-- CORE LOGIC ENGINE SCRIPT -->
    <script>
        // GLOBAL CART STORAGE IN-MEMORY STATE WITH LOCALSTORAGE RETRIEVAL
        let cart = JSON.parse(localStorage.getItem('cyber_cart')) || [];
        let currentSelectedInspect = null;
        let selectedPaymentMethod = 'bank';
        let configOrderMode = 'single';

        // INICIALIZADOR GLOBAL
        window.addEventListener('DOMContentLoaded', () => {
            lucide.createIcons();
            updateCartUI();

            // Simulación Preloader fluido
            let pct = 0;
            const bar = document.getElementById('progress-bar');
            const pctText = document.getElementById('loading-percentage');
            const statusText = document.getElementById('loading-status');

            const statuses = [
                'CREATING QUANTUM REACTION CORE...',
                'SYNTHESIZING MATRIX INGREDIENTS...',
                'CONNECTING PROTOCOL NETWORKS...',
                'SYSTEM READY'
            ];

            const interval = setInterval(() => {
                pct += 4;
                if(pct > 30) statusText.innerText = statuses[1];
                if(pct > 65) statusText.innerText = statuses[2];
                if(pct >= 100) {
                    pct = 100;
                    statusText.innerText = statuses[3];
                    clearInterval(interval);
                    gsap.to('#preloader', { opacity: 0, duration: 0.6, delay: 0.2, onComplete: () => {
                        document.getElementById('preloader').style.display = 'none';
                        // Animación Entrada Hero
                        gsap.to('#main-header', { opacity: 1, duration: 0.8 });
                        gsap.to('#sys-status', { opacity: 1, duration: 0.8 });
                    }});
                }
                bar.style.width = pct + '%';
                pctText.innerText = pct + '%';
            }, 50);

            initQuantumDomeThreeEngine();
        });

        // --- TOAST SYSTEMS FEEDBACK ---
        function showToast(message, type = 'success') {
            const container = document.getElementById('toast-container');
            const toast = document.createElement('div');
            toast.className = `glassmorphism p-4 text-xs font-cyber tracking-wider text-white border border-l-4 flex items-center gap-3 transition-all duration-300 transform translate-x-12 opacity-0 pointer-events-auto shadow-xl ${type === 'success' ? 'border-l-green-500' : 'border-l-neonRed'}`;

            const icon = type === 'success' ? 'check-circle' : 'alert-triangle';
            toast.innerHTML = `<i data-lucide="${icon}" class="${type === 'success' ? 'text-green-400' : 'text-neonRed'} w-4 h-4"></i> <span>${message}</span>`;

            container.appendChild(toast);
            lucide.createIcons({attrs: {class: 'w-4 h-4'}});

            gsap.to(toast, { opacity: 1, x: 0, duration: 0.3, onComplete: () => {
                setTimeout(() => {
                    gsap.to(toast, { opacity: 0, x: 20, duration: 0.3, onComplete: () => toast.remove() });
                }, 3000);
            }});
        }

        // --- CART LOGIC MACHINERY ---
        function toggleCart() {
            const panel = document.getElementById('cart-panel');
            panel.classList.toggle('translate-x-full');
        }

        function quickAddToCart(id, name, price) {
            addToCartEngine(id, name, price, 1, 'Estándar');
        }

        function addToCartEngine(id, name, price, qty = 1, type = 'Estándar') {
            const uniqueKey = `${id}-${type}`;
            const existingIndex = cart.findIndex(item => item.uniqueKey === uniqueKey);

            if(existingIndex > -1) {
                cart[existingIndex].qty += qty;
            } else {
                cart.push({ uniqueKey, id, name, price: parseFloat(price), qty, type });
            }

            saveAndSyncCart();
            showToast(`AÑADIDO: ${name.toUpperCase()} [${type.toUpperCase()}]`);
        }

        function saveAndSyncCart() {
            localStorage.setItem('cyber_cart', JSON.stringify(cart));
            updateCartUI();
        }

        function updateCartUI() {
            const container = document.getElementById('cart-items-container');
            const badge = document.getElementById('cart-badge');
            const sysCount = document.getElementById('sys-cart-count');
            const totalText = document.getElementById('cart-total-price');

            container.innerHTML = '';
            let totalItemCount = 0;
            let totalPrice = 0;

            if(cart.length === 0) {
                container.innerHTML = `<div class="text-center text-gray-600 font-cyber text-xs py-12">// NO REACTION CORES ACTIVE //</div>`;
            } else {
                cart.forEach((item, index) => {
                    totalItemCount += item.qty;
                    totalPrice += (item.price * item.qty);

                    const div = document.createElement('div');
                    div.className = 'p-3 bg-cyberDark/80 border border-white/5 rounded flex justify-between items-center text-xs font-mono';
                    div.innerHTML = `
                        <div class="space-y-1">
                            <div class="font-cyber font-bold text-white text-[13px] uppercase">${item.name}</div>
                            <div class="text-[10px] text-neonOrange font-cyber tracking-widest">[MODO: ${item.type}]</div>
                            <div class="text-gray-500 text-[11px]">$${item.price.toFixed(2)} c/u</div>
                        </div>
                        <div class="flex items-center gap-3">
                            <div class="flex items-center bg-cyberBlack rounded border border-white/10">
                                <button onclick="changeQty(${index}, -1)" class="px-2 py-1 text-gray-400 hover:text-neonRed">-</button>
                                <span class="px-1 text-white text-[11px] font-cyber">${item.qty}</span>
                                <button onclick="changeQty(${index}, 1)" class="px-2 py-1 text-gray-400 hover:text-neonOrange">+</button>
                            </div>
                            <button onclick="removeCartItem(${index})" class="text-gray-500 hover:text-neonRed transition-colors pl-1"><i data-lucide="trash-2" class="w-4 h-4"></i></button>
                        </div>
                    `;
                    container.appendChild(div);
                });
            }

            // Actualizar Badges e Interfaces Numéricas
            if(totalItemCount > 0) {
                badge.innerText = totalItemCount;
                badge.classList.remove('hidden');
            } else {
                badge.classList.add('hidden');
            }

            sysCount.innerText = totalItemCount;
            totalText.innerText = `$${totalPrice.toFixed(2)}`;
            lucide.createIcons();
        }

        function changeQty(index, offset) {
            cart[index].qty += offset;
            if(cart[index].qty <= 0) {
                cart.splice(index, 1);
            }
            saveAndSyncCart();
        }

        function removeCartItem(index) {
            cart.splice(index, 1);
            saveAndSyncCart();
        }

        // --- CONFIGURADOR MATRIZ MODEL LOGIC ---
        function openConfiguratorModal() {
            document.getElementById('configurator-modal').style.display = 'flex';
            calculateOrderTotal();
        }

        function closeConfiguratorModal() {
            document.getElementById('configurator-modal').style.display = 'none';
        }

        function setOrderMode(mode) {
            configOrderMode = mode;
            const singleBtn = document.getElementById('mode-single');
            const comboBtn = document.getElementById('mode-combo');

            if(mode === 'single') {
                singleBtn.className = "py-2 text-xs font-cyber border bg-neonOrange text-white border-neonOrange";
                comboBtn.className = "py-2 text-xs font-cyber border border-white/10 text-gray-400 bg-white/5 hover:bg-white/10";
            } else {
                comboBtn.className = "py-2 text-xs font-cyber border bg-neonOrange text-white border-neonOrange";
                singleBtn.className = "py-2 text-xs font-cyber border border-white/10 text-gray-400 bg-white/5 hover:bg-white/10";
            }
            calculateOrderTotal();
        }

        function calculateOrderTotal() {
            const select = document.getElementById('config-product');
            const basePrice = parseFloat(select.value);
            const upgrade = (configOrderMode === 'combo') ? 5.00 : 0.00;
            const total = basePrice + upgrade;

            document.getElementById('diag-base').innerText = `$${basePrice.toFixed(2)}`;
            document.getElementById('diag-upgrade').innerText = `$${upgrade.toFixed(2)}`;
            document.getElementById('config-total').innerText = `$${total.toFixed(2)}`;
        }

        function addConfiguredToCart() {
            const select = document.getElementById('config-product');
            const selectedOpt = select.options[select.selectedIndex];
            const id = selectedOpt.getAttribute('data-id');
            const name = selectedOpt.getAttribute('data-name');
            const basePrice = parseFloat(selectedOpt.value);
            const finalPrice = basePrice + ((configOrderMode === 'combo') ? 5.00 : 0.00);

            addToCartEngine(id, name, finalPrice, 1, configOrderMode === 'combo' ? 'Combo Upgrade' : 'Individual');
            closeConfiguratorModal();
            toggleCart(); // Desplegar carrito lateral al añadir configuración avanzada
        }

        // --- PRODUCT INSPECTOR DETALLES ---
        function openInspectModal(name, price, tag, desc) {
            currentSelectedInspect = { name, price, tag, desc };
            document.getElementById('inspect-tag').innerText = tag;
            document.getElementById('inspect-title').innerText = name;
            document.getElementById('inspect-price').innerText = `$${price.toFixed(2)}`;
            document.getElementById('inspect-desc').innerText = desc;
            document.getElementById('inspect-modal').style.display = 'flex';
        }

        function closeInspectModal() {
            document.getElementById('inspect-modal').style.display = 'none';
        }

        function addInspectedToCart() {
            if(currentSelectedInspect) {
                addToCartEngine('inspected', currentSelectedInspect.name, currentSelectedInspect.price, 1, 'Detalles');
                closeInspectModal();
            }
        }

        // --- CHECKOUT GATEWAY PROCESSING (LOGOS Y SPINNERS REALES) ---
        function openGatewayModal() {
            if(cart.length === 0) {
                showToast("EL CARRITO DEBE CONTENER COMPONENTES", "error");
                return;
            }

            // Calcular total acumulado de todo el carrito
            let totalPrice = 0;
            cart.forEach(item => totalPrice += (item.price * item.qty));

            document.getElementById('gateway-total-price').innerText = `$${totalPrice.toFixed(2)}`;
            document.getElementById('gateway-modal').style.display = 'flex';
            selectPaymentTab('bank');
        }

        function closeGatewayModal() {
            document.getElementById('gateway-modal').style.display = 'none';
        }

        function selectPaymentTab(type) {
            selectedPaymentMethod = type;
            const tabBank = document.getElementById('tab-bank');
            const tabPaypal = document.getElementById('tab-paypal');
            const detailsBody = document.getElementById('payment-details-body');

            tabBank.className = "p-3 bg-white/5 border text-gray-400 border-white/10 text-xs rounded font-cyber flex flex-col items-center justify-center gap-2 hover:bg-white/10 transition-all";
            tabPaypal.className = "p-3 bg-white/5 border text-gray-400 border-white/10 text-xs rounded font-cyber flex flex-col items-center justify-center gap-2 hover:bg-white/10 transition-all";

            if(type === 'bank') {
                tabBank.className = "p-3 bg-cyberDark border border-neonOrange text-white text-xs rounded font-cyber flex flex-col items-center justify-center gap-2 transition-all";
                detailsBody.innerHTML = `
                    <div class="space-y-2">
                        <div class="flex justify-between items-center border-b border-white/5 pb-2 mb-2">
                            <span class="text-[9px] text-gray-500">MÉTODOS PROCESADOS:</span>
                            <div class="flex gap-2 text-[10px] text-white font-bold tracking-widest">VISA // MASTERCARD</div>
                        </div>
                        <input type="text" required class="w-full bg-cyberBlack border border-white/10 rounded px-3 py-1.5 text-xs text-white placeholder-gray-700 focus:outline-none" placeholder="NÚMERO DE TARJETA SEGURO">
                        <div class="grid grid-cols-2 gap-2">
                            <input type="text" required class="w-full bg-cyberBlack border border-white/10 rounded px-3 py-1.5 text-xs text-white placeholder-gray-700 focus:outline-none" placeholder="MM/YY">
                            <input type="text" required class="w-full bg-cyberBlack border border-white/10 rounded px-3 py-1.5 text-xs text-white placeholder-gray-700 focus:outline-none" placeholder="CVV">
                        </div>
                    </div>
                `;
            } else {
                tabPaypal.className = "p-3 bg-cyberDark border border-neonOrange text-white text-xs rounded font-cyber flex flex-col items-center justify-center gap-2 transition-all";
                detailsBody.innerHTML = `
                    <div class="space-y-2 py-2 text-center">
                        <p class="text-[10px] text-gray-400 mb-2">PAGOS REDIRECCIONADOS VÍA PAYPAL SECURE INTEGRATION</p>
                        <input type="email" required class="w-full bg-cyberBlack border border-white/10 rounded px-3 py-1.5 text-xs text-white placeholder-gray-700 text-center focus:outline-none" placeholder="paypal-account@matrix.com">
                    </div>
                `;
            }
        }

        function executeFinalPaymentProcess() {
            const btn = document.getElementById('btn-final-pay');
            const txt = document.getElementById('pay-btn-text');

            // Feedback de carga Profesional (Spinner inyectado temporalmente)
            btn.disabled = true;
            txt.innerHTML = `<svg class="animate-spin -ml-1 mr-3 h-4 w-4 text-white inline-block" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24"><circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle><path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path></svg> VERIFICANDO TRANSMISIÓN BANCARIA...`;

            setTimeout(() => {
                // Éxito de flujo transaccional
                btn.disabled = false;
                txt.innerText = "EJECUTAR PAGO SEGURO";
                closeGatewayModal();

                // Vaciar Carrito
                cart = [];
                saveAndSyncCart();

                showToast("TRANSFERENCIA GLOBAL PROCESADA COMPLETADA", "success");
                if(!document.getElementById('cart-panel').classList.contains('translate-x-full')) {
                    toggleCart();
                }
            }, 2000);
        }

        // --- THREE.JS INNOVADORA: EXPERIENCIA INMERSIVA DE DOMO CUÁNTICO ---
        function initQuantumDomeThreeEngine() {
            const canvas = document.getElementById('webgl-canvas');
            const scene = new THREE.Scene();

            // Configurar Cámara Perspectiva global integrada al fondo de sección Hero
            const camera = new THREE.PerspectiveCamera(60, window.innerWidth / window.innerHeight, 0.1, 1000);
            camera.position.z = 7;

            const renderer = new THREE.WebGLRenderer({ canvas: canvas, alpha: true, antialias: true });
            renderer.setSize(window.innerWidth, window.innerHeight);
            renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));

            // ELEMENTO CENTRAL: El Domo de Datos Ciberpunk Translúcido
            const domeGeometry = new THREE.IcosahedronGeometry(2.2, 2);
            const domeMaterial = new THREE.MeshBasicMaterial({
                color: 0xff5722,
                wireframe: true,
                transparent: true,
                opacity: 0.15
            });
            const quantumDome = new THREE.Mesh(domeGeometry, domeMaterial);
            scene.add(quantumDome);

            // ANILLO ORBITAL DE DATOS FLOTANTE ALREDEDOR DEL DOMO
            const ringGeometry = new THREE.RingGeometry(3.2, 3.3, 30);
            const ringMaterial = new THREE.MeshBasicMaterial({
                color: 0xe60026,
                side: THREE.DoubleSide,
                transparent: true,
                opacity: 0.4,
                wireframe: true
            });
            const orbitalRing = new THREE.Mesh(ringGeometry, ringMaterial);
            orbitalRing.rotation.x = Math.PI / 2.5;
            scene.add(orbitalRing);

            // INGREDIENTES MOLECULARES FLOTANTES (Partículas Abstractas Ciberpunk)
            const particlesCount = 40;
            const particlesGeometry = new THREE.BufferGeometry();
            const positions = new Float32Array(particlesCount * 3);

            for (let i = 0; i < particlesCount * 3; i += 3) {
                // Posicionar flotando dentro del espacio geométrico del Domo
                positions[i] = (Math.random() - 0.5) * 5;
                positions[i + 1] = (Math.random() - 0.5) * 5;
                positions[i + 2] = (Math.random() - 0.5) * 5;
            }

            particlesGeometry.setAttribute('position', new THREE.BufferAttribute(positions, 3));
            const particlesMaterial = new THREE.PointsMaterial({
                size: 0.08,
                color: 0xffb300,
                transparent: true,
                opacity: 0.8
            });
            const ingredientParticles = new THREE.Points(particlesGeometry, particlesMaterial);
            scene.add(ingredientParticles);

            // INTERACTIVIDAD RECONOCIMIENTO DE COORDENADAS CURSOR MOUSE
            let mouseX = 0, mouseY = 0;
            let targetX = 0, targetY = 0;

            window.addEventListener('mousemove', (e) => {
                mouseX = (e.clientX - window.innerWidth / 2) / 100;
                mouseY = (e.clientY - window.innerHeight / 2) / 100;
            });

            // LOOP DE RENDERIZADO CINEMÁTICO AUTÓNOMO CON INTERACCIÓN REACTIVA
            const clock = new THREE.Clock();

            function animate() {
                requestAnimationFrame(animate);
                const elapsedTime = clock.getElapsedTime();

                // Rotaciones Autónomas continuas
                quantumDome.rotation.y = elapsedTime * 0.15;
                quantumDome.rotation.x = elapsedTime * 0.05;
                orbitalRing.rotation.z = -elapsedTime * 0.2;
                ingredientParticles.rotation.y = -elapsedTime * 0.08;

                // Suavizado Lerp para el seguimiento reactivo del cursor del ratón hacia los ingredientes
                targetX = mouseX * 0.3;
                targetY = mouseY * 0.3;

                ingredientParticles.position.x += (targetX - ingredientParticles.position.x) * 0.05;
                ingredientParticles.position.y += (-targetY - ingredientParticles.position.y) * 0.05;
                quantumDome.position.x += (targetX - quantumDome.position.x) * 0.02;

                renderer.render(scene, camera);
            }

            animate();

            // CAPTURA DE REDIMENSIÓN DE PANTALLA ADAPTATIVA
            window.addEventListener('resize', () => {
                camera.aspect = window.innerWidth / window.innerHeight;
                camera.updateProjectionMatrix();
                renderer.setSize(window.innerWidth, window.innerHeight);
            });
        }
    </script>
</body>
</html>