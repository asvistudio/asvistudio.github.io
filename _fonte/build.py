"""Gera o site estático do Asvi Studio em OUT (GitHub Pages, sem build no servidor).

Uso: python3 build.py <pasta-de-saída> <email-de-contato>
"""
import os
import sys

OUT = sys.argv[1]
EMAIL = sys.argv[2]
SITE = "https://asvistudio.github.io"
UPDATED = {"pt": "8 de dezembro de 2026", "en": "December 8, 2026"}
PLAY = "https://play.google.com/store/apps/details?id=app.foco360"

# Pares de páginas (pt, en) para o seletor de idioma e o hreflang.
PAGES = {
    "home": ("/", "/en/"),
    "app": ("/foco360/", "/en/foco360/"),
    "privacy": ("/foco360/privacidade/", "/en/foco360/privacy/"),
    "terms": ("/foco360/termos/", "/en/foco360/terms/"),
    "support": ("/suporte/", "/en/support/"),
}

T = {
    "pt": {
        "nav_app": "Foco360",
        "nav_support": "Suporte",
        "switch": "EN",
        "switch_label": "Read in English",
        "footer_tag": "Asvi Studio · apps pequenos, feitos com cuidado. Brasil.",
        "privacy": "Privacidade do Foco360",
        "terms": "Termos de uso",
        "support": "Suporte",
        "skip": "Pular para o conteúdo",
    },
    "en": {
        "nav_app": "Foco360",
        "nav_support": "Support",
        "switch": "PT",
        "switch_label": "Ler em português",
        "footer_tag": "Asvi Studio · small apps, made with care. Brazil.",
        "privacy": "Foco360 privacy",
        "terms": "Terms of use",
        "support": "Support",
        "skip": "Skip to content",
    },
}


def page(lang, key, title, desc, body):
    i = 0 if lang == "pt" else 1
    other = 1 - i
    t = T[lang]
    path = PAGES[key][i]
    alt_pt, alt_en = PAGES[key]
    cur = lambda k: ' aria-current="page"' if k == key else ""
    home = PAGES["home"][i]
    return f"""<!DOCTYPE html>
<html lang="{'pt-BR' if lang == 'pt' else 'en'}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{SITE}{path}">
<link rel="alternate" hreflang="pt-BR" href="{SITE}{alt_pt}">
<link rel="alternate" hreflang="en" href="{SITE}{alt_en}">
<link rel="alternate" hreflang="x-default" href="{SITE}{alt_en}">
<meta name="theme-color" content="#0b0b0f">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{SITE}/assets/asvi-icon-512.png">
<link rel="icon" href="/assets/asvi-logo.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/asvi-icon-512.png">
<link rel="preload" href="/assets/unbounded.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/style.css">
<style>.skip{{position:absolute;left:-999px}}.skip:focus{{left:12px;top:12px;z-index:99;background:var(--lime);color:#0b0b0f;padding:8px 14px;border-radius:10px}}</style>
</head>
<body>
<a class="skip" href="#main">{t['skip']}</a>
<header class="top"><div class="wrap">
  <a class="brand" href="{home}"><img src="/assets/asvi-logo.svg" alt="" width="34" height="34">Asvi Studio</a>
  <nav class="nav" aria-label="Menu">
    <a href="{PAGES['app'][i]}"{cur('app')}>{t['nav_app']}</a>
    <a class="hide-sm" href="{PAGES['support'][i]}"{cur('support')}>{t['nav_support']}</a>
    <a class="lang" href="{PAGES[key][other]}" hreflang="{'en' if lang == 'pt' else 'pt-BR'}" lang="{'en' if lang == 'pt' else 'pt-BR'}" title="{t['switch_label']}">{t['switch']}</a>
  </nav>
</div></header>
<main id="main">
{body}
</main>
<footer><div class="wrap">
  <span>© 2026 {t['footer_tag']}</span>
  <nav aria-label="Links">
    <a href="{PAGES['privacy'][i]}">{t['privacy']}</a>
    <a href="{PAGES['terms'][i]}">{t['terms']}</a>
    <a href="{PAGES['support'][i]}">{t['support']}</a>
    <a href="mailto:{EMAIL}">{EMAIL}</a>
  </nav>
</div></footer>
</body>
</html>
"""


def write(path, html):
    full = os.path.join(OUT, path.strip("/"), "index.html") if path != "/" else os.path.join(OUT, "index.html")
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(html)


# ---------------------------------------------------------------- Início

HOME = {
    "pt": f"""
<div class="wrap hero">
  <span class="eyebrow">Estúdio independente · Brasil</span>
  <h1>Apps pequenos,<br>feitos com <span class="hl">cuidado</span>.</h1>
  <p class="lead">A Asvi Studio cria apps simples e bonitos que respeitam o seu tempo e a sua privacidade. Sem login, sem servidor guardando a sua vida e sem anúncio no meio do que importa.</p>
  <div class="actions">
    <a class="btn primary" href="/foco360/">Conheça o Foco360</a>
    <a class="btn ghost" href="/suporte/">Falar com a gente</a>
  </div>
</div>
<section><div class="wrap">
  <h2 class="section-title">Nosso app</h2>
  <a class="app-card" href="/foco360/">
    <img src="/assets/foco360-icon.png" alt="Ícone do Foco360" width="112" height="112">
    <div>
      <h3>Foco360</h3>
      <p>Timer Pomodoro sem culpa, com um mascote que cresce junto com as suas horas de foco.</p>
      <div class="chips"><span class="chip lime">Android</span><span class="chip">Funciona offline</span><span class="chip">Sem conta</span><span class="chip">10 idiomas</span></div>
    </div>
  </a>
</div></section>
<section><div class="wrap">
  <h2 class="section-title">O que a gente promete</h2>
  <div class="grid">
    <div class="card"><div class="dot l">1</div><h3>Seus dados ficam com você</h3><p>Nossos apps guardam tudo no seu aparelho. Não temos servidor, não pedimos cadastro e não vemos o que você faz.</p></div>
    <div class="card"><div class="dot p">2</div><h3>Anúncio só se você quiser</h3><p>Nada de banner ou vídeo surpresa. Quando existe anúncio, é um vídeo opcional que você escolhe assistir.</p></div>
    <div class="card"><div class="dot c">3</div><h3>Feito para durar</h3><p>Apps testados com cuidado antes de cada versão, com novidades a cada poucos meses e correções quando precisa.</p></div>
  </div>
</div></section>
""",
    "en": f"""
<div class="wrap hero">
  <span class="eyebrow">Independent studio · Brazil</span>
  <h1>Small apps,<br>made with <span class="hl">care</span>.</h1>
  <p class="lead">Asvi Studio makes simple, good-looking apps that respect your time and your privacy. No login, no server holding your life, and no ads in the middle of what matters.</p>
  <div class="actions">
    <a class="btn primary" href="/en/foco360/">Meet Foco360</a>
    <a class="btn ghost" href="/en/support/">Get in touch</a>
  </div>
</div>
<section><div class="wrap">
  <h2 class="section-title">Our app</h2>
  <a class="app-card" href="/en/foco360/">
    <img src="/assets/foco360-icon.png" alt="Foco360 icon" width="112" height="112">
    <div>
      <h3>Foco360</h3>
      <p>A guilt-free Pomodoro timer, with a mascot that grows with your focus hours.</p>
      <div class="chips"><span class="chip lime">Android</span><span class="chip">Works offline</span><span class="chip">No account</span><span class="chip">10 languages</span></div>
    </div>
  </a>
</div></section>
<section><div class="wrap">
  <h2 class="section-title">What we promise</h2>
  <div class="grid">
    <div class="card"><div class="dot l">1</div><h3>Your data stays with you</h3><p>Our apps keep everything on your device. We have no server, ask for no sign-up and can't see what you do.</p></div>
    <div class="card"><div class="dot p">2</div><h3>Ads only if you want them</h3><p>No banners, no surprise videos. Where there are ads, it's an optional video you choose to watch.</p></div>
    <div class="card"><div class="dot c">3</div><h3>Built to last</h3><p>Apps carefully tested before every release, with new features every few months and fixes when needed.</p></div>
  </div>
</div></section>
""",
}

# ---------------------------------------------------------------- Foco360

APP = {
    "pt": f"""
<div class="wrap app-hero">
  <div>
    <span class="eyebrow">Android · em breve no Google Play</span>
    <h1>Foco360</h1>
    <p class="lead">Timer Pomodoro para estudar e trabalhar com foco e calma, sem se sentir cobrado. Funciona offline, sem conta e sem anúncio no meio do foco.</p>
    <div class="actions">
      <a class="btn primary" href="{PLAY}">Ver no Google Play</a>
      <a class="btn ghost" href="/foco360/privacidade/">Privacidade</a>
    </div>
  </div>
  <img class="icon" src="/assets/foco360-icon.png" alt="Ícone do Foco360: o mascote Orbi com um anel, como um planeta" width="200" height="200">
</div>
<section><div class="wrap">
  <div class="grid">
    <div class="card"><div class="dot l">✓</div><h3>Timer que não falha</h3><p>O tempo continua certo com a tela apagada, com o app fechado e até depois de reiniciar o celular.</p></div>
    <div class="card"><div class="dot p">♥</div><h3>Sem culpa</h3><p>Perdeu um dia? Nada some. Escudos protegem a sua sequência e metas contam a semana do seu jeito.</p></div>
    <div class="card"><div class="dot c">★</div><h3>Um mascote só seu</h3><p>O Orbi nasce no seu celular e cresce com as suas horas de foco. São 150 mascotes para colecionar.</p></div>
  </div>
</div></section>
<section><div class="narrow">
  <h2 class="section-title">Tudo o que vem nele</h2>
  <ul class="list">
    <li>Pomodoro, ciclos personalizados e o modo Flow, que deixa você continuar enquanto estiver rendendo.</li>
    <li>Metas em dias por semana, calendário do mês, recordes e álbum de adesivos.</li>
    <li>Etiquetas de foco (Estudo, Trabalho ou as suas) para ver para onde vai o seu tempo.</li>
    <li>Widget do mascote, atalhos no ícone e bloco nas Configurações rápidas.</li>
    <li>Não perturbe opcional só durante o foco, e sons de foco gerados no próprio app.</li>
    <li>Exportar e importar os seus dados em um arquivo <code>.json</code>, quando quiser.</li>
    <li>Tema escuro e claro, e 10 idiomas.</li>
  </ul>
</div></section>
<section><div class="narrow">
  <h2 class="section-title">Grátis, com extras opcionais</h2>
  <p class="lead" style="margin-top:0">O app é gratuito. Quem quiser pode comprar o Foco360 Plus ou coleções de mascotes pelo Google Play (compra única, sem assinatura) ou assistir a um vídeo opcional para testar um item por 24 horas. Nunca há anúncio na tela de foco, na pausa ou ao começar e concluir um ciclo.</p>
  <div class="actions"><a class="btn ghost" href="/foco360/termos/">Termos de uso</a><a class="btn ghost" href="/suporte/">Suporte</a></div>
</div></section>
""",
    "en": f"""
<div class="wrap app-hero">
  <div>
    <span class="eyebrow">Android · coming soon to Google Play</span>
    <h1>Foco360</h1>
    <p class="lead">A Pomodoro timer to study and work with focus and calm, without feeling pressured. Works offline, with no account and no ads in the middle of your focus.</p>
    <div class="actions">
      <a class="btn primary" href="{PLAY}">See it on Google Play</a>
      <a class="btn ghost" href="/en/foco360/privacy/">Privacy</a>
    </div>
  </div>
  <img class="icon" src="/assets/foco360-icon.png" alt="Foco360 icon: the mascot Orbi with a ring, like a planet" width="200" height="200">
</div>
<section><div class="wrap">
  <div class="grid">
    <div class="card"><div class="dot l">✓</div><h3>A timer that doesn't fail</h3><p>Time stays right with the screen off, with the app closed and even after your phone restarts.</p></div>
    <div class="card"><div class="dot p">♥</div><h3>Guilt-free</h3><p>Missed a day? Nothing disappears. Shields protect your streak and goals count your week your way.</p></div>
    <div class="card"><div class="dot c">★</div><h3>A mascot of your own</h3><p>Orbi is born on your phone and grows with your focus hours. There are 150 mascots to collect.</p></div>
  </div>
</div></section>
<section><div class="narrow">
  <h2 class="section-title">What's inside</h2>
  <ul class="list">
    <li>Pomodoro, custom cycles and Flow mode, which lets you keep going while you're on a roll.</li>
    <li>Goals in days per week, a monthly calendar, records and a sticker album.</li>
    <li>Focus tags (Study, Work or your own) to see where your time goes.</li>
    <li>Mascot widget, app icon shortcuts and a Quick Settings tile.</li>
    <li>Optional Do Not Disturb during focus only, and focus sounds generated by the app itself.</li>
    <li>Export and import your data in a <code>.json</code> file whenever you want.</li>
    <li>Dark and light themes, and 10 languages.</li>
  </ul>
</div></section>
<section><div class="narrow">
  <h2 class="section-title">Free, with optional extras</h2>
  <p class="lead" style="margin-top:0">The app is free. If you like, you can buy Foco360 Plus or mascot collections through Google Play (one-time purchases, no subscription), or watch an optional video to try an item for 24 hours. There are never ads on the focus screen, during breaks, or when a cycle starts or ends.</p>
  <div class="actions"><a class="btn ghost" href="/en/foco360/terms/">Terms of use</a><a class="btn ghost" href="/en/support/">Support</a></div>
</div></section>
""",
}

# ---------------------------------------------------------------- Privacidade

PRIVACY = {
    "pt": f"""
<article class="narrow prose legal">
  <h1>Política de privacidade do Foco360</h1>
  <p class="meta">Última atualização: {UPDATED['pt']} · <a href="/en/foco360/privacy/" hreflang="en" lang="en">Read in English</a></p>

  <div class="summary">
    <p>Em resumo</p>
    <ul>
      <li>O Foco360 não tem login, cadastro nem servidor. Seus focos, metas e mascotes ficam só no seu celular.</li>
      <li>A Asvi Studio não recebe, não vende e não tem acesso aos seus dados. Só lemos o que você mesmo nos mandar por e-mail.</li>
      <li>O app não usa o ID de publicidade do Android.</li>
      <li>O SDK de anúncios da Google só é ligado se você pedir um vídeo opcional. As compras passam pelo Google Play.</li>
    </ul>
  </div>

  <nav class="toc" aria-label="Nesta página">
    <a href="#quem">Quem somos</a><a href="#guarda">O que fica no celular</a><a href="#backup">Backup e exportação</a><a href="#compras">Compras</a><a href="#anuncios">Vídeo premiado</a><a href="#permissoes">Permissões</a><a href="#relato">Relatar um problema</a><a href="#direitos">Seus direitos</a><a href="#contato">Contato</a>
  </nav>

  <h2 id="quem">Quem somos</h2>
  <p>O Foco360 (pacote <code>app.foco360</code>) é um app da Asvi Studio, um estúdio independente do Brasil. Esta política vale para o app Foco360 para Android e explica, em linguagem simples, o que acontece com os seus dados. Ela segue a Lei Geral de Proteção de Dados (LGPD, Lei 13.709/2018) e as regras do Google Play.</p>

  <h2 id="guarda">O que o app guarda no seu celular</h2>
  <p>Tudo fica em arquivos privados do app, no próprio aparelho:</p>
  <ul>
    <li>suas configurações (tempos do timer, metas, tema, idioma, som, etiquetas de foco);</li>
    <li>seu histórico de focos (início, fim, duração e etiqueta de cada sessão), incluindo a lixeira de 30 dias;</li>
    <li>o timer em andamento, para ele continuar certo se o app fechar ou o celular reiniciar;</li>
    <li>seus mascotes, cores, níveis e missões;</li>
    <li>uma cópia das compras confirmadas pelo Google Play e dos itens liberados por vídeo (que valem 24 horas), para o app abrir já com o que é seu.</li>
  </ul>
  <p>O app não tem servidor, não pede login e não envia esses dados para a Asvi Studio nem para ninguém. Não usamos ferramentas de análise (analytics) nem de relatório de falhas. Não coletamos nome, e-mail, localização, contatos, fotos, arquivos ou áudio.</p>

  <h2 id="backup">Backup e exportação</h2>
  <ul>
    <li><strong>Backup do Android.</strong> Se o backup estiver ligado no seu celular, o Android pode copiar suas configurações e seu histórico para a sua conta Google, como faz com outros apps. Isso é controlado por você nas configurações do Android e segue a <a href="https://policies.google.com/privacy">política de privacidade do Google</a>. O timer em andamento, as compras e os itens de vídeo não entram nesse backup.</li>
    <li><strong>Exportar e importar.</strong> Em Ajustes, você pode salvar seus dados em um arquivo <code>.json</code>, no lugar que escolher, e importar esse arquivo depois. O arquivo fica com você: se enviar para alguém ou para uma nuvem, ele segue as regras desse destino.</li>
  </ul>

  <h2 id="compras">Compras (Google Play)</h2>
  <p>O Foco360 Plus, as coleções de mascotes e os outros extras são compras únicas feitas pelo Google Play Faturamento. O pagamento, o cartão e os dados da sua conta Google ficam com o Google. O app recebe só a confirmação da compra (qual item, o número do pedido e a assinatura digital do Google), confere essa assinatura no próprio aparelho e guarda uma cópia local. A Asvi Studio pode ver no Google Play Console os relatórios de vendas que o Google fornece a todo desenvolvedor. Veja a <a href="https://policies.google.com/privacy">política de privacidade do Google</a>.</p>

  <h2 id="anuncios">Vídeo premiado (opcional)</h2>
  <p>Nas telas Personalizar e Mascotes, você pode escolher assistir a um vídeo curto para testar um item por 24 horas. Só quando você pede o primeiro vídeo o app liga o SDK de anúncios do Google (Google Mobile Ads, AdMob). Se você nunca pedir um vídeo, o app não fala com nenhum servidor de anúncios.</p>
  <ul>
    <li><strong>Consentimento.</strong> Antes do vídeo, o app consulta a Plataforma de Mensagens ao Usuário (UMP) do Google. Onde a lei pede (por exemplo, no Espaço Econômico Europeu, no Reino Unido e na Suíça), aparece um formulário para você escolher como seus dados podem ser usados pelos anúncios. Você pode mudar a escolha quando quiser em Ajustes &gt; Privacidade dos anúncios, ou na Ajuda.</li>
    <li><strong>Sem ID de publicidade.</strong> O app remove a permissão do ID de publicidade do Android e não usa esse identificador.</li>
    <li><strong>O que o Google pode coletar.</strong> Ao carregar e mostrar o vídeo, o SDK do Google pode coletar o endereço IP, informações do aparelho e do app, identificadores do próprio SDK, interações com o anúncio e dados de diagnóstico, para mostrar o vídeo, medir o anúncio e evitar fraude. Esses dados vão para o Google, criptografados, e não para a Asvi Studio. Saiba mais em <a href="https://policies.google.com/technologies/partner-sites">Como o Google usa dados de apps parceiros</a> e controle anúncios em <a href="https://myadcenter.google.com">Minha Central de Anúncios</a>.</li>
    <li><strong>Onde nunca há anúncio.</strong> Na tela de foco, na pausa, ao começar ou concluir um ciclo e em qualquer momento que você não tenha pedido.</li>
  </ul>

  <h2 id="permissoes">Permissões que o app usa</h2>
  <div class="tablewrap"><table>
    <tr><th>Permissão</th><th>Para quê</th></tr>
    <tr><td>Notificações</td><td>Mostrar o tempo correndo e avisar o fim do foco e da pausa.</td></tr>
    <tr><td>Alarmes exatos</td><td>Avisar o fim do ciclo na hora certa. Sem ela, o aviso pode atrasar um pouco.</td></tr>
    <tr><td>Serviço em primeiro plano</td><td>Manter o timer vivo enquanto uma etapa corre.</td></tr>
    <tr><td>Iniciar após reiniciar</td><td>Mostrar o timer pausado depois que o celular liga de novo.</td></tr>
    <tr><td>Vibração</td><td>Vibrar no fim do ciclo, se você quiser.</td></tr>
    <tr><td>Acesso ao Não perturbe (opcional)</td><td>Silenciar o celular só durante o foco, se você liberar nos ajustes do Android.</td></tr>
    <tr><td>Internet</td><td>Usada apenas pelos componentes do Google Play (compras) e do vídeo premiado. As funções do timer não usam internet.</td></tr>
  </table></div>

  <h2 id="relato">Relatar um problema</h2>
  <p>Em Ajustes &gt; Sobre, o botão "Relatar um problema" abre o seu app de e-mail com uma mensagem pronta para a Asvi Studio. Além do que você escrever, ela já traz a versão do Foco360, a versão do Android, o fabricante e o modelo do celular e o idioma do app, para a gente conseguir repetir o problema. Você vê tudo antes de enviar e pode apagar o que quiser.</p>
  <ul>
    <li>Nada sai do celular até você tocar em enviar no seu app de e-mail. O Foco360 não envia nada sozinho.</li>
    <li>A mensagem não leva seu histórico, suas configurações, suas compras nem outro dado do app.</li>
    <li>Se você enviar, recebemos o seu endereço de e-mail e o que estiver na mensagem. Usamos isso só para responder e resolver o problema, e você pode pedir para apagarmos a conversa pelo mesmo e-mail.</li>
  </ul>

  <h2 id="criancas">Crianças</h2>
  <p>O Foco360 não é direcionado a crianças menores de 13 anos e não coleta dados pessoais de crianças de forma consciente.</p>

  <h2 id="direitos">Seus direitos e como apagar seus dados</h2>
  <ul>
    <li>Desinstalar o app apaga todos os dados dele do celular. Você também pode apagar sessões no Histórico (elas vão para a lixeira e somem de vez em 30 dias).</li>
    <li>Para apagar o backup do Android, use as configurações de backup da sua conta Google.</li>
    <li>Pela LGPD (e por leis parecidas, como o GDPR), você pode pedir acesso, correção ou exclusão de dados. Como a Asvi Studio não guarda dados seus, normalmente não haverá nada nosso a apagar, mas responderemos qualquer pedido pelo e-mail abaixo. Dados tratados pelo Google seguem as ferramentas e a política do Google.</li>
  </ul>

  <h2 id="seguranca">Segurança</h2>
  <p>Os dados ficam na área privada do app, protegida pelo Android. A comunicação dos componentes do Google (compras e anúncios) usa conexão criptografada (HTTPS).</p>

  <h2 id="mudancas">Mudanças nesta política</h2>
  <p>Se o app mudar a forma como lida com dados, atualizaremos esta página e a data no topo antes da nova versão chegar ao Google Play.</p>

  <h2 id="contato">Contato</h2>
  <p>Dúvidas ou pedidos sobre privacidade: <a class="mail" href="mailto:{EMAIL}">{EMAIL}</a></p>
</article>
""",
    "en": f"""
<article class="narrow prose legal">
  <h1>Foco360 privacy policy</h1>
  <p class="meta">Last updated: {UPDATED['en']} · <a href="/foco360/privacidade/" hreflang="pt-BR" lang="pt-BR">Ler em português</a></p>

  <div class="summary">
    <p>In short</p>
    <ul>
      <li>Foco360 has no login, no sign-up and no server. Your focus sessions, goals and mascots stay on your phone only.</li>
      <li>Asvi Studio does not receive, sell or have access to your data. We only read what you choose to email us.</li>
      <li>The app does not use the Android advertising ID.</li>
      <li>Google's ads SDK is only turned on if you ask for an optional video. Purchases go through Google Play.</li>
    </ul>
  </div>

  <nav class="toc" aria-label="On this page">
    <a href="#who">Who we are</a><a href="#stored">What stays on your phone</a><a href="#backup">Backup and export</a><a href="#purchases">Purchases</a><a href="#ads">Rewarded video</a><a href="#permissions">Permissions</a><a href="#report">Report a problem</a><a href="#rights">Your rights</a><a href="#contact">Contact</a>
  </nav>

  <h2 id="who">Who we are</h2>
  <p>Foco360 (package <code>app.foco360</code>) is an app by Asvi Studio, an independent studio based in Brazil. This policy covers the Foco360 app for Android and explains, in plain language, what happens to your data. It follows Brazil's General Data Protection Law (LGPD, Law 13,709/2018) and Google Play's rules.</p>

  <h2 id="stored">What the app keeps on your phone</h2>
  <p>Everything is stored in the app's private files, on the device itself:</p>
  <ul>
    <li>your settings (timer lengths, goals, theme, language, sound, focus tags);</li>
    <li>your focus history (start, end, length and tag of each session), including the 30-day trash;</li>
    <li>the running timer, so it stays correct if the app closes or the phone restarts;</li>
    <li>your mascots, colors, levels and missions;</li>
    <li>a copy of purchases confirmed by Google Play and of items unlocked by video (valid for 24 hours), so the app opens with what's yours.</li>
  </ul>
  <p>The app has no server, asks for no login and does not send this data to Asvi Studio or anyone else. We use no analytics and no crash-reporting tools. We do not collect your name, email, location, contacts, photos, files or audio.</p>

  <h2 id="backup">Backup and export</h2>
  <ul>
    <li><strong>Android backup.</strong> If backup is on for your phone, Android may copy your settings and history to your Google account, as it does for other apps. You control this in Android settings, and it follows <a href="https://policies.google.com/privacy">Google's privacy policy</a>. The running timer, purchases and video items are not included in that backup.</li>
    <li><strong>Export and import.</strong> In Settings, you can save your data to a <code>.json</code> file, wherever you choose, and import it later. The file stays with you: if you send it to someone or to a cloud service, it follows that destination's rules.</li>
  </ul>

  <h2 id="purchases">Purchases (Google Play)</h2>
  <p>Foco360 Plus, mascot collections and other extras are one-time purchases made through Google Play Billing. Payment, card and Google account details stay with Google. The app only receives the purchase confirmation (which item, the order number and Google's digital signature), checks that signature on the device and keeps a local copy. Asvi Studio can see in the Google Play Console the sales reports that Google provides to every developer. See <a href="https://policies.google.com/privacy">Google's privacy policy</a>.</p>

  <h2 id="ads">Rewarded video (optional)</h2>
  <p>On the Customize and Mascots screens, you can choose to watch a short video to try an item for 24 hours. Only when you ask for your first video does the app turn on Google's ads SDK (Google Mobile Ads, AdMob). If you never ask for a video, the app never talks to any ad server.</p>
  <ul>
    <li><strong>Consent.</strong> Before the video, the app checks Google's User Messaging Platform (UMP). Where the law requires it (for example in the European Economic Area, the UK and Switzerland), a form lets you choose how your data may be used for ads. You can change your choice at any time in Settings &gt; Ad privacy, or in Help.</li>
    <li><strong>No advertising ID.</strong> The app removes the Android advertising ID permission and does not use that identifier.</li>
    <li><strong>What Google may collect.</strong> When loading and showing the video, Google's SDK may collect your IP address, device and app information, the SDK's own identifiers, ad interactions and diagnostics, to show the video, measure the ad and prevent fraud. This data goes to Google, encrypted, not to Asvi Studio. Learn more at <a href="https://policies.google.com/technologies/partner-sites">How Google uses information from partner apps</a> and manage ads at <a href="https://myadcenter.google.com">My Ad Center</a>.</li>
    <li><strong>Where there are never ads.</strong> On the focus screen, during breaks, when a cycle starts or ends, and at any time you didn't ask for one.</li>
  </ul>

  <h2 id="permissions">Permissions the app uses</h2>
  <div class="tablewrap"><table>
    <tr><th>Permission</th><th>What for</th></tr>
    <tr><td>Notifications</td><td>Show the running time and tell you when focus or a break ends.</td></tr>
    <tr><td>Exact alarms</td><td>Tell you the cycle ended right on time. Without it, the alert may be a little late.</td></tr>
    <tr><td>Foreground service</td><td>Keep the timer alive while a step is running.</td></tr>
    <tr><td>Run at startup</td><td>Show the paused timer after the phone turns back on.</td></tr>
    <tr><td>Vibration</td><td>Vibrate when a cycle ends, if you want.</td></tr>
    <tr><td>Do Not Disturb access (optional)</td><td>Silence the phone during focus only, if you allow it in Android settings.</td></tr>
    <tr><td>Internet</td><td>Used only by the Google Play (purchases) and rewarded video components. The timer features don't use the internet.</td></tr>
  </table></div>

  <h2 id="report">Report a problem</h2>
  <p>In Settings &gt; About, the "Report a problem" button opens your email app with a ready-made message to Asvi Studio. Besides what you write, it already includes the Foco360 version, the Android version, the phone's maker and model and the app language, so we can reproduce the problem. You see everything before sending and can delete anything you want.</p>
  <ul>
    <li>Nothing leaves your phone until you tap send in your email app. Foco360 never sends anything on its own.</li>
    <li>The message does not include your history, settings, purchases or any other app data.</li>
    <li>If you send it, we receive your email address and whatever is in the message. We use it only to reply and fix the problem, and you can ask us to delete the conversation by replying to the same email.</li>
  </ul>

  <h2 id="children">Children</h2>
  <p>Foco360 is not directed at children under 13 and does not knowingly collect personal data from children.</p>

  <h2 id="rights">Your rights and deleting your data</h2>
  <ul>
    <li>Uninstalling the app deletes all of its data from the phone. You can also delete sessions in History (they go to the trash and are gone for good after 30 days).</li>
    <li>To delete the Android backup, use your Google account's backup settings.</li>
    <li>Under the LGPD (and similar laws, such as the GDPR), you can ask to access, correct or delete data. Since Asvi Studio keeps no data about you, there will usually be nothing on our side to delete, but we'll answer any request at the email below. Data processed by Google follows Google's tools and policy.</li>
  </ul>

  <h2 id="security">Security</h2>
  <p>Data stays in the app's private storage, protected by Android. Google's components (purchases and ads) communicate over an encrypted connection (HTTPS).</p>

  <h2 id="changes">Changes to this policy</h2>
  <p>If the app changes how it handles data, we'll update this page and the date at the top before the new version reaches Google Play.</p>

  <h2 id="contact">Contact</h2>
  <p>Privacy questions or requests: <a class="mail" href="mailto:{EMAIL}">{EMAIL}</a></p>
</article>
""",
}

# ---------------------------------------------------------------- Termos

TERMS = {
    "pt": f"""
<article class="narrow prose legal">
  <h1>Termos de uso do Foco360</h1>
  <p class="meta">Última atualização: {UPDATED['pt']} · <a href="/en/foco360/terms/" hreflang="en" lang="en">Read in English</a></p>

  <h2>1. Aceite</h2>
  <p>Ao instalar ou usar o Foco360, você concorda com estes termos e com a <a href="/foco360/privacidade/">política de privacidade</a>. Se não concordar, não use o app. O uso também segue os Termos de Serviço do Google Play.</p>

  <h2>2. O que é o app</h2>
  <p>O Foco360 é um timer de foco no método Pomodoro, feito pela Asvi Studio. É uma ferramenta de organização pessoal: não é um serviço médico, psicológico nem de produtividade garantida.</p>

  <h2>3. Licença de uso</h2>
  <p>Você recebe uma licença pessoal, gratuita, não exclusiva e intransferível para usar o app no seu aparelho. Não é permitido copiar, revender, modificar para burlar compras ou anúncios, nem fazer engenharia reversa do app, exceto onde a lei permitir. Nome, ícone, mascotes, artes e textos do Foco360 pertencem à Asvi Studio. As fontes usadas no app seguem a SIL Open Font License.</p>

  <h2>4. Seus dados</h2>
  <p>Seus dados ficam no seu aparelho e você é responsável por eles. Se desinstalar o app ou trocar de celular sem backup, eles podem se perder. Use o backup do Android ou exporte um arquivo <code>.json</code> em Ajustes. Arquivos importados de outra fonte são conferidos e limpos, mas você só deve importar arquivos em que confia.</p>

  <h2>5. Compras</h2>
  <ul>
    <li>As compras (Foco360 Plus, coleções e outros extras) são únicas, sem assinatura, e feitas pelo Google Play, que cuida do pagamento, do preço na sua moeda e dos impostos.</li>
    <li>O que você compra fica ligado à sua conta Google. Para recuperar em outro aparelho, entre com a mesma conta e use "Restaurar compras".</li>
    <li>Reembolsos seguem a <a href="https://support.google.com/googleplay/answer/2479637">política de reembolso do Google Play</a>. Em até 48 horas você pode pedir direto ao Google; depois disso, escreva para nós. Os direitos do Código de Defesa do Consumidor continuam valendo.</li>
    <li>Itens que você ganha com foco, níveis ou missões não estão à venda e não têm atalho pago.</li>
  </ul>

  <h2>6. Vídeo premiado</h2>
  <p>O vídeo é opcional. Assistir até o fim libera o item escolhido por 24 horas, contadas a partir do momento em que você ganha a recompensa. Se não houver vídeo disponível (por exemplo, sem internet ou sem consentimento), o item continua bloqueado e nada é cobrado. O vídeo não dá posse permanente do item.</p>

  <h2>7. Disponibilidade e mudanças</h2>
  <p>Trabalhamos para o timer ser confiável, mas o app depende do Android e das configurações do fabricante (como economia de bateria). O app é oferecido "no estado em que se encontra". Podemos melhorar, mudar ou retirar funções em novas versões, sempre mantendo o que você comprou enquanto o app estiver disponível.</p>

  <h2>8. Responsabilidade</h2>
  <p>Na medida permitida pela lei, a Asvi Studio não responde por perdas indiretas, como compromissos perdidos ou dados apagados por desinstalação, falha do aparelho ou do sistema. Nada aqui limita direitos que a lei brasileira garante ao consumidor.</p>

  <h2>9. Lei aplicável</h2>
  <p>Estes termos seguem as leis do Brasil. Se você é consumidor, vale o foro do seu domicílio.</p>

  <h2>10. Mudanças nestes termos</h2>
  <p>Se mudarmos estes termos, atualizaremos esta página e a data no topo. Continuar usando o app depois disso significa que você concorda com a nova versão.</p>

  <h2>Contato</h2>
  <p><a class="mail" href="mailto:{EMAIL}">{EMAIL}</a></p>
</article>
""",
    "en": f"""
<article class="narrow prose legal">
  <h1>Foco360 terms of use</h1>
  <p class="meta">Last updated: {UPDATED['en']} · <a href="/foco360/termos/" hreflang="pt-BR" lang="pt-BR">Ler em português</a></p>

  <h2>1. Acceptance</h2>
  <p>By installing or using Foco360, you agree to these terms and to the <a href="/en/foco360/privacy/">privacy policy</a>. If you don't agree, don't use the app. Use of the app is also subject to the Google Play Terms of Service.</p>

  <h2>2. What the app is</h2>
  <p>Foco360 is a Pomodoro focus timer made by Asvi Studio. It is a personal organization tool, not a medical, psychological or guaranteed-productivity service.</p>

  <h2>3. License</h2>
  <p>You get a personal, free, non-exclusive, non-transferable license to use the app on your device. You may not copy, resell, modify the app to get around purchases or ads, or reverse engineer it, except where the law allows. Foco360's name, icon, mascots, art and texts belong to Asvi Studio. The fonts used in the app are under the SIL Open Font License.</p>

  <h2>4. Your data</h2>
  <p>Your data stays on your device and you are responsible for it. If you uninstall the app or change phones without a backup, it may be lost. Use Android backup or export a <code>.json</code> file in Settings. Files imported from other sources are checked and cleaned, but you should only import files you trust.</p>

  <h2>5. Purchases</h2>
  <ul>
    <li>Purchases (Foco360 Plus, collections and other extras) are one-time, with no subscription, and made through Google Play, which handles payment, local pricing and taxes.</li>
    <li>What you buy is tied to your Google account. To get it back on another device, sign in with the same account and use "Restore purchases".</li>
    <li>Refunds follow the <a href="https://support.google.com/googleplay/answer/2479637">Google Play refund policy</a>. Within 48 hours you can ask Google directly; after that, write to us. Any consumer rights you have under your local law still apply.</li>
    <li>Items earned through focus, levels or missions are not for sale and have no paid shortcut.</li>
  </ul>

  <h2>6. Rewarded video</h2>
  <p>The video is optional. Watching it to the end unlocks the chosen item for 24 hours, starting when you earn the reward. If no video is available (for example, offline or without consent), the item stays locked and nothing is charged. A video does not give permanent ownership of the item.</p>

  <h2>7. Availability and changes</h2>
  <p>We work to make the timer reliable, but the app depends on Android and on manufacturer settings (such as battery saving). The app is provided "as is". We may improve, change or remove features in new versions, while keeping what you bought for as long as the app is available.</p>

  <h2>8. Liability</h2>
  <p>To the extent permitted by law, Asvi Studio is not liable for indirect losses, such as missed commitments or data deleted by uninstalling, device failure or system failure. Nothing here limits rights the law gives you as a consumer.</p>

  <h2>9. Governing law</h2>
  <p>These terms are governed by the laws of Brazil. If you are a consumer, the courts of your place of residence apply where the law says so.</p>

  <h2>10. Changes to these terms</h2>
  <p>If we change these terms, we'll update this page and the date at the top. Continuing to use the app after that means you accept the new version.</p>

  <h2>Contact</h2>
  <p><a class="mail" href="mailto:{EMAIL}">{EMAIL}</a></p>
</article>
""",
}

# ---------------------------------------------------------------- Suporte

SUPPORT = {
    "pt": f"""
<article class="narrow prose">
  <h1>Suporte</h1>
  <p class="lead">Dúvida, problema ou ideia para o Foco360? Escreva para a gente. Respondemos em português, inglês ou espanhol, normalmente em até 2 dias úteis.</p>
  <p><a class="mail" href="mailto:{EMAIL}?subject=Foco360">{EMAIL}</a></p>
  <p class="meta">Se for um problema, conte o que aconteceu. No app, Ajustes &gt; Sobre &gt; Relatar um problema já preenche a versão do app, a do Android e o modelo do celular. Não precisa mandar seus dados do app.</p>

  <h2>Perguntas frequentes</h2>
  <h3>O timer atrasou ou parou com a tela apagada</h3>
  <p>Alguns celulares (Xiaomi, Samsung, Motorola e outros) fecham apps para economizar bateria. Em Ajustes &gt; Timer confiável, o app mostra o passo a passo para o seu aparelho e o pedido de alarme exato.</p>
  <h3>Troquei de celular. Como levo meus dados?</h3>
  <p>No celular antigo, abra Ajustes &gt; Exportar e salve o arquivo <code>.json</code>. No novo, use Ajustes &gt; Importar. O backup do Android também leva suas configurações e seu histórico, se estiver ligado.</p>
  <h3>Comprei e não apareceu</h3>
  <p>Confira se o Google Play está com a mesma conta Google da compra e toque em "Restaurar compras" na tela Personalizar. Compras pendentes (boleto, por exemplo) só liberam quando o pagamento é confirmado.</p>
  <h3>Quero um reembolso</h3>
  <p>Em até 48 horas, peça direto no Google Play (play.google.com &gt; Histórico de pedidos). Depois disso, escreva para o e-mail acima com o número do pedido (começa com GPA.).</p>
  <h3>Como mudo minhas escolhas de anúncios?</h3>
  <p>Em Ajustes &gt; Privacidade dos anúncios (aparece onde a lei exige o consentimento). Veja também a <a href="/foco360/privacidade/">política de privacidade</a>.</p>
  <h3>Como apago meus dados?</h3>
  <p>Desinstalar o app apaga tudo do celular. A Asvi Studio não guarda nenhuma cópia.</p>
</article>
""",
    "en": f"""
<article class="narrow prose">
  <h1>Support</h1>
  <p class="lead">A question, a problem or an idea for Foco360? Write to us. We answer in Portuguese, English or Spanish, usually within 2 business days.</p>
  <p><a class="mail" href="mailto:{EMAIL}?subject=Foco360">{EMAIL}</a></p>
  <p class="meta">If it's a problem, tell us what happened. In the app, Settings &gt; About &gt; Report a problem already fills in the app version, Android version and phone model. You don't need to send your app data.</p>

  <h2>FAQ</h2>
  <h3>The timer was late or stopped with the screen off</h3>
  <p>Some phones (Xiaomi, Samsung, Motorola and others) close apps to save battery. In Settings &gt; Reliable timer, the app shows the steps for your device and the exact alarm request.</p>
  <h3>I changed phones. How do I move my data?</h3>
  <p>On the old phone, open Settings &gt; Export and save the <code>.json</code> file. On the new one, use Settings &gt; Import. Android backup also brings your settings and history, if it's on.</p>
  <h3>I bought something and it didn't show up</h3>
  <p>Check that Google Play is using the same Google account as the purchase and tap "Restore purchases" on the Customize screen. Pending payments only unlock once the payment is confirmed.</p>
  <h3>I want a refund</h3>
  <p>Within 48 hours, ask Google Play directly (play.google.com &gt; Order history). After that, email us with the order number (it starts with GPA.).</p>
  <h3>How do I change my ad choices?</h3>
  <p>In Settings &gt; Ad privacy (shown where the law requires consent). See also the <a href="/en/foco360/privacy/">privacy policy</a>.</p>
  <h3>How do I delete my data?</h3>
  <p>Uninstalling the app deletes everything from the phone. Asvi Studio keeps no copy.</p>
</article>
""",
}

META = {
    "home": {
        "pt": ("Asvi Studio · apps pequenos, feitos com cuidado", "Estúdio independente do Brasil que cria apps simples, bonitos e que respeitam a sua privacidade. Criadores do Foco360."),
        "en": ("Asvi Studio · small apps, made with care", "Independent studio from Brazil making simple, good-looking apps that respect your privacy. Makers of Foco360."),
    },
    "app": {
        "pt": ("Foco360 · Pomodoro sem culpa", "Timer Pomodoro para Android que funciona offline, sem conta e sem anúncio no meio do foco, com um mascote que cresce com você."),
        "en": ("Foco360 · Guilt-free Pomodoro", "A Pomodoro timer for Android that works offline, with no account and no ads during focus, and a mascot that grows with you."),
    },
    "privacy": {
        "pt": ("Política de privacidade do Foco360 · Asvi Studio", "Como o Foco360 trata seus dados: tudo no seu celular, sem login, sem servidor e sem ID de publicidade."),
        "en": ("Foco360 privacy policy · Asvi Studio", "How Foco360 handles your data: everything on your phone, no login, no server and no advertising ID."),
    },
    "terms": {
        "pt": ("Termos de uso do Foco360 · Asvi Studio", "Termos de uso do app Foco360, compras pelo Google Play e vídeo premiado."),
        "en": ("Foco360 terms of use · Asvi Studio", "Terms of use for the Foco360 app, Google Play purchases and rewarded video."),
    },
    "support": {
        "pt": ("Suporte · Asvi Studio", "Fale com a Asvi Studio sobre o Foco360: dúvidas, problemas, compras e privacidade."),
        "en": ("Support · Asvi Studio", "Contact Asvi Studio about Foco360: questions, problems, purchases and privacy."),
    },
}

BODIES = {"home": HOME, "app": APP, "privacy": PRIVACY, "terms": TERMS, "support": SUPPORT}

for key, bodies in BODIES.items():
    for idx, lang in enumerate(("pt", "en")):
        title, desc = META[key][lang]
        write(PAGES[key][idx], page(lang, key, title, desc, bodies[lang]))

# 404 bilíngue
nf = page("pt", "home", "Página não encontrada · Asvi Studio", "Página não encontrada.", """
<div class="wrap hero">
  <span class="eyebrow">404</span>
  <h1>Essa órbita<br>não <span class="hl">existe</span>.</h1>
  <p class="lead">A página que você procurou não está aqui. / This page doesn't exist.</p>
  <div class="actions"><a class="btn primary" href="/">Início</a><a class="btn ghost" href="/en/">Home (English)</a></div>
</div>
""")
with open(os.path.join(OUT, "404.html"), "w", encoding="utf-8") as f:
    f.write(nf)

with open(os.path.join(OUT, "robots.txt"), "w") as f:
    f.write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")

urls = [p for pair in PAGES.values() for p in pair]
with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for u in urls:
        f.write(f"  <url><loc>{SITE}{u}</loc></url>\n")
    f.write("</urlset>\n")

open(os.path.join(OUT, ".nojekyll"), "w").close()
print("ok", len(urls), "páginas")
