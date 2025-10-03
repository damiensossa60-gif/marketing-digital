import streamlit as st

# --- Configuration ---
st.set_page_config(
    page_title="Business & Marketing Digital",
    page_icon="💼",
    layout="wide"
)

# --- Fonctions par page ---
def accueil():
    st.header("Accueil")
    st.write("""
    Ici, tu peux partager des *conseils de business en ligne*, 
    du contenu éducatif, et des ressources pour aider ton audience à réussir.  
    """)
    st.image("https://source.unsplash.com/800x400/?business,marketing", caption="Stratégies digitales")

def blog():
    st.header("Articles & Conseils 📑")
    st.subheader("5 Stratégies pour réussir en Marketing Digital")
    st.write("""
    1️⃣ Crée du contenu de qualité  
    2️⃣ Utilise les réseaux sociaux pour toucher ton audience  
    3️⃣ Optimise ton site pour le SEO  
    4️⃣ Mets en place des campagnes publicitaires ciblées  
    5️⃣ Analyse tes données pour améliorer tes performances  
    """)
    st.subheader("Vidéo inspirante 🎥")
    st.video("https://www.youtube.com/watch?v=dQw4w9WgXcQ")  # Remplace par ta vidéo

def outils():
    st.header("Outils Marketing ⚙")
    st.write("Quelques outils utiles pour ton business :")

    outils = {
        "Canva": "https://www.canva.com/",
        "Google Analytics": "https://analytics.google.com/",
        "Meta Business Suite": "https://business.facebook.com/",
        "Mailchimp": "https://mailchimp.com/"
    }

    for nom, lien in outils.items():
        st.markdown(f"👉 [{nom}]({lien})")

def monetisation():
    st.header("Monétisation 💰")

    st.subheader("📘 Ebook à vendre")
    st.write("Apprends les secrets du marketing digital avec mon ebook exclusif 🚀")
    st.download_button(
        label="📥 Télécharger un extrait gratuit",
        data="Ceci est un extrait gratuit de ton ebook.",
        file_name="extrait_ebook.txt",
        mime="text/plain"
    )

    st.markdown("---")
    st.subheader("💼 Services")
    st.write("""
    - Coaching en marketing digital  
    - Création de contenu pour réseaux sociaux  
    - Publicité Facebook & Google Ads  
    """)
    st.markdown("👉 Pour réserver un service, contacte-moi via la page *Contact*")

    st.markdown("---")
    st.subheader("Paiement sécurisé")
    st.write("Tu peux intégrer un bouton de paiement PayPal ou Stripe ici 👇")

    st.markdown("""
    <a href="https://www.paypal.com/paypalme/toncompte" target="_blank">
        <button style="background-color:#ffc439;border:none;padding:10px 20px;
        border-radius:5px;font-size:16px;cursor:pointer;">
            🔒 Payer avec PayPal
        </button>
    </a>
    """, unsafe_allow_html=True)

def contact():
    st.header("Contact 📩")
    st.write("Tu peux créer un petit formulaire de contact ici 👇")

    nom = st.text_input("Nom")
    email = st.text_input("Email")
    message = st.text_area("Message")

    if st.button("Envoyer"):
        if nom and email and message:
            st.success(f"Merci {nom}, ton message a bien été envoyé ✅")
        else:
            st.warning("Merci de remplir tous les champs avant d’envoyer !")

# --- Menu principal ---
menu = {
    "Accueil": accueil,
    "Blog": blog,
    "Outils": outils,
    "Monétisation": monetisation,
    "Contact": contact
}

choix = st.sidebar.radio("Navigation", list(menu.keys()))
menu[choix]()  # Appel de la fonction correspondante