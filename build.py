#!/usr/bin/env python3
"""
Lean Habit: gizlilik politikası ve destek sayfaları (GitHub Pages).

Metni değiştirmek için aşağıdaki CONTENT sözlüğünü düzenle, tarihi (UPDATED) güncelle
ve çalıştır:  python3 build.py
Çıktı: index.html ve <dil>/privacy/, <dil>/support/ klasörleri.

Sayfalar dışarıdan hiçbir şey yüklemez (yazı tipi, betik, analitik yok); yalnızca HTML + CSS.
"""
from urllib.parse import quote
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LANGS = ['tr', 'en', 'de', 'fr', 'ar']
NAMES = {'tr': 'Türkçe', 'en': 'English', 'de': 'Deutsch', 'fr': 'Français', 'ar': 'العربية'}

# Son güncelleme tarihi, her dilde yazılışıyla.
UPDATED = {
    'tr': '12 Aralık 2026',
    'en': '12 December 2026',
    'de': '12. Dezember 2026',
    'fr': '12 décembre 2026',
    'ar': '12 ديسمبر 2026',
}

# İletişim e-postası henüz yok. Eklenince buraya yaz (ör. 'destek@ornek.com'); sayfalar otomatik güncellenir.
CONTACT_EMAIL = 'karacansoft@gmail.com'

# Bölüm: (başlık, [paragraf veya madde listesi, ...]); madde listesi = Python listesi.
CONTENT = {
    'tr': {
        'tagline': 'Sade bir alışkanlık ve odak takipçisi.',
        'privacy': 'Gizlilik Politikası',
        'support': 'Destek',
        'updated': 'Son güncelleme',
        'privacy_lead': 'Lean Habit, alışkanlık ve odak takibi için bir uygulamadır. Kısaca: <strong>kişisel verilerini toplamıyoruz.</strong> Hesap, sunucu, reklam veya izleme yoktur; uygulamayı nasıl kullandığın analiz edilmez. Uygulamaya girdiğin her şey yalnızca senin telefonunda saklanır.',
        'privacy_sections': [
            ('Telefonunda saklananlar', [
                'Aşağıdakiler yalnızca cihazında, uygulamanın kendi depolama alanında tutulur; bize ya da üçüncü taraflara gönderilmez:',
                [
                    'Alışkanlıkların, tamamlama kayıtları ve saatleri, miktarlar, hatırlatma ayarları ve arşiv',
                    'Odaklan oturumlarının günlük özeti',
                    'Seçtiğin günlük ruh hali (Eh işte / İyiyim / Harika) ve buna göre ayarlanan günlük hedefler',
                    'Ayarlar (dil, tema, bitiş sesi, düğme konumu)',
                    'Namaz vakitleri için konum (koordinat ve il adı), yalnızca bu özelliği kullanırsan',
                    'Ücretsiz denemenin başlangıç günü ve aboneliğin bitiş tarihi',
                ],
            ]),
            ('Konum', [
                'Konum yalnızca namaz alışkanlığında, sen istediğinde ve izin verdiğinde, uygulama açıkken alınır. Namaz vakitleri telefonda hesaplanır; bulunduğun il, telefondaki çevrimdışı il listesinden bulunur (adres sorgusu yapılmaz). Konumun hiçbir sunucuya gönderilmez. İzni istediğin zaman telefonunun ayarlarından kaldırabilirsin.',
            ]),
            ('Bildirimler', [
                'Hatırlatmalar ve vakit bildirimleri, telefonun içinde zamanlanan yerel bildirimlerdir. Bildirim göndermek için sunucu ya da cihaz kimliği kullanılmaz.',
            ]),
            ('Abonelik ve ödeme', [
                'Abonelik Apple App Store veya Google Play üzerinden satın alınır. Ödeme bilgilerini biz görmeyiz; ödemeyi Apple ya da Google işler ve onların gizlilik politikaları geçerlidir. Uygulama, telefondaki mağaza kaydından yalnızca aboneliğinin etkin olup olmadığını ve ne zamana kadar geçerli olduğunu öğrenir.',
            ]),
            ('Uygulama güncellemeleri', [
                'Uygulama, hata düzeltmelerini ve yenilikleri alabilmek için açılırken Expo (650 Industries, Inc.) güncelleme sunucusuna yeni bir sürüm olup olmadığını sorar. Bu istekte yalnızca teknik bilgiler gider: uygulamanın sürümü, platform (iOS/Android), güncelleme kanalı ve bu kuruluma özgü, rastgele üretilmiş bir kimlik. Alışkanlık verilerin, konumun veya kişisel bilgilerin gönderilmez. Her internet bağlantısında olduğu gibi IP adresin bu sunucu tarafından görülebilir.',
                'Bir güncelleme telefonda açılamazsa, sonraki istekte açılamayan güncellemelerin kimlikleri ve uygulamanın açılmasını durduran son hatanın kısa teknik metni de gönderilir. Expo bu bilgileri bizim adımıza işler: bir güncellemenin kaç kuruluma ulaştığını ve kaçında açılamadığını sayar, kademeli dağıtımda güncellemenin hangi kurulumlara gideceğini seçer. Bu bilgiler reklam için kullanılmaz ve başka uygulamaların verileriyle birleştirilmez.',
            ]),
            ('Yedekleme', [
                'Telefonunun kendi yedekleme özelliği (iCloud Yedekleme, Android yedeklemesi) açıksa, uygulamanın verileri işletim sisteminin yedeğine dahil olabilir. Bu yedekleri Apple ya da Google yönetir; bizim erişimimiz yoktur.',
            ]),
            ('Verilerini silme', [
                'Bir alışkanlığı uygulama içinden arşivleyebilir ya da kalıcı olarak silebilirsin. Uygulamayı telefondan silmek tüm verilerini de siler. iPhone ve iPad’de yalnızca ücretsiz deneme tarihlerini içeren küçük bir kayıt, deneme süresinin yeniden başlamaması için Anahtar Zinciri’nde kalabilir; bu kayıtta kişisel bilgi yoktur.',
            ]),
            ('Çocuklar', [
                'Uygulama kimseden kişisel veri toplamaz; buna çocuklar da dahildir.',
            ]),
            ('Değişiklikler', [
                'Bu politika değişirse güncel hâli bu sayfada yayınlanır ve yukarıdaki tarih değişir.',
            ]),
        ],
        'contact': 'İletişim',
        'contact_pending': 'İletişim adresi yakında bu sayfaya eklenecek.',
        'contact_text': 'Sorular ve geri bildirim için:',
        'support_lead': 'Lean Habit ile ilgili sık sorulan sorular.',
        'faq': [
            ('Ücretsiz deneme nasıl işler?',
             'Uygulamayı ilk açtığın günden itibaren 14 gün boyunca, hiçbir onay ya da ödeme bilgisi istenmeden tüm özellikleri kullanırsın. Sonrasında devam etmek için yıllık abonelik gerekir. Deneme bitse de verilerin silinmez; abone olunca kaldığın yerden devam edersin.'),
            ('Aboneliği nasıl iptal ederim?',
             'iPhone ve iPad: Ayarlar → adın → Abonelikler → Lean Habit. Android: Google Play → profil → Ödemeler ve abonelikler → Abonelikler. Yenileme tarihinden en az 24 saat önce iptal edersen bir sonraki yıl için ücret alınmaz.'),
            ('Telefonumu değiştirdim; aboneliğimi nasıl geri alırım?',
             'Uygulamada Ayarlar → Abonelik → Abonelik ekranını aç → Satın alımları geri yükle. Aynı Apple Kimliği ya da Google hesabıyla giriş yapmış olman yeterli.'),
            ('Verilerim yeni telefona taşınır mı?',
             'Verilerin yalnızca telefonda tutulur; hesap ya da bulut eşitlemesi yoktur. Yeni telefonunu eskisinin yedeğinden (iCloud ya da Android yedeği) kurarsan veriler genellikle yedekle birlikte gelir.'),
            ('Namaz vakitleri nasıl hesaplanıyor?',
             'Türkiye Diyanet İşleri Başkanlığı’nın yöntemiyle, konumuna göre telefonda hesaplanır. Konum izni vermezsen uygulama varsayılan bir şehrin vakitlerini kullanır.'),
        ],
        'languages': 'Diller',
    },
    'en': {
        'tagline': 'A simple habit and focus tracker.',
        'privacy': 'Privacy Policy',
        'support': 'Support',
        'updated': 'Last updated',
        'privacy_lead': 'Lean Habit is an app for tracking habits and focus. In short: <strong>we don’t collect your personal data.</strong> There is no account, no server, no ads and no tracking, and nobody analyses how you use the app. Everything you enter stays on your phone.',
        'privacy_sections': [
            ('What is stored on your phone', [
                'The following is kept only on your device, in the app’s own storage; it is not sent to us or to any third party:',
                [
                    'Your habits, completion records and times, amounts, reminder settings and archive',
                    'A daily summary of your Focus sessions',
                    'Your daily mood choice (So-so / I’m good / Great) and the daily targets adjusted to it',
                    'Settings (language, theme, end sound, button position)',
                    'Location for prayer times (coordinates and province name), only if you use this feature',
                    'The start day of your free trial and the expiry date of your subscription',
                ],
            ]),
            ('Location', [
                'Location is only read for the prayer habit, when you ask for it and allow it, while the app is open. Prayer times are calculated on the phone; your province is looked up in an offline list on the phone (no address lookup is made). Your location is never sent to any server. You can revoke the permission at any time in your phone’s settings.',
            ]),
            ('Notifications', [
                'Reminders and prayer time alerts are local notifications scheduled on the phone itself. No server or device identifier is used to send notifications.',
            ]),
            ('Subscription and payment', [
                'The subscription is purchased through the Apple App Store or Google Play. We never see your payment details; Apple or Google processes the payment, and their privacy policies apply. From the store record on your phone, the app only learns whether your subscription is active and until when it is valid.',
            ]),
            ('App updates', [
                'To receive bug fixes and improvements, the app asks the Expo (650 Industries, Inc.) update server whether a new version is available when it opens. This request contains only technical information: the app version, the platform (iOS/Android), the update channel and a randomly generated identifier for this installation. Your habit data, location and personal information are not sent. As with any internet connection, your IP address may be visible to this server.',
                'If an update fails to open on the phone, the next request also includes the identifiers of the updates that failed and the short technical text of the last error that stopped the app from opening. Expo processes this information on our behalf: it counts how many installations an update reached and how many could not open it, and decides which installations receive an update during a gradual rollout. This information is not used for advertising and is not combined with data from other apps.',
            ]),
            ('Backups', [
                'If your phone’s own backup feature (iCloud Backup, Android backup) is turned on, the app’s data may be included in the operating system’s backup. Those backups are managed by Apple or Google; we have no access to them.',
            ]),
            ('Deleting your data', [
                'You can archive a habit or delete it permanently inside the app. Deleting the app from your phone deletes all of its data. On iPhone and iPad, a small record containing only the free trial dates may remain in the Keychain so that the trial does not restart; it contains no personal information.',
            ]),
            ('Children', [
                'The app collects no personal data from anyone, including children.',
            ]),
            ('Changes', [
                'If this policy changes, the current version will be published on this page and the date above will change.',
            ]),
        ],
        'contact': 'Contact',
        'contact_pending': 'A contact address will be added to this page soon.',
        'contact_text': 'For questions and feedback:',
        'support_lead': 'Frequently asked questions about Lean Habit.',
        'faq': [
            ('How does the free trial work?',
             'For 14 days from the day you first open the app, you can use every feature without any confirmation or payment details. After that, a yearly subscription is needed to continue. Your data is not deleted when the trial ends; once you subscribe, you pick up where you left off.'),
            ('How do I cancel my subscription?',
             'iPhone and iPad: Settings → your name → Subscriptions → Lean Habit. Android: Google Play → profile → Payments and subscriptions → Subscriptions. If you cancel at least 24 hours before the renewal date, you won’t be charged for the next year.'),
            ('I changed phones. How do I get my subscription back?',
             'In the app, go to Settings → Subscription → Open subscription screen → Restore purchases. You just need to be signed in with the same Apple ID or Google account.'),
            ('Will my data move to a new phone?',
             'Your data is kept only on the phone; there is no account or cloud sync. If you set up your new phone from a backup of the old one (iCloud or Android backup), the data usually comes along with it.'),
            ('How are prayer times calculated?',
             'They are calculated on the phone for your location, using the method of Türkiye’s Presidency of Religious Affairs (Diyanet). If you don’t allow location access, the app uses the times of a default city.'),
        ],
        'languages': 'Languages',
    },
    'de': {
        'tagline': 'Ein schlichter Gewohnheits- und Fokus-Tracker.',
        'privacy': 'Datenschutzerklärung',
        'support': 'Hilfe',
        'updated': 'Zuletzt aktualisiert',
        'privacy_lead': 'Lean Habit ist eine App, mit der du Gewohnheiten und Fokuszeiten verfolgst. Kurz gesagt: <strong>Wir erheben keine personenbezogenen Daten.</strong> Es gibt kein Konto, keinen Server, keine Werbung und kein Tracking, und deine Nutzung wird nicht ausgewertet. Alles, was du eingibst, bleibt auf deinem Telefon.',
        'privacy_sections': [
            ('Was auf deinem Telefon gespeichert wird', [
                'Folgendes wird ausschließlich auf deinem Gerät im Speicher der App abgelegt und weder an uns noch an Dritte übermittelt:',
                [
                    'Deine Gewohnheiten, Erledigungen und Uhrzeiten, Mengen, Erinnerungseinstellungen und das Archiv',
                    'Eine tägliche Zusammenfassung deiner Fokus-Sitzungen',
                    'Deine tägliche Stimmung (Geht so / Gut / Super) und die daran angepassten Tagesziele',
                    'Einstellungen (Sprache, Design, Endton, Position der Schaltfläche)',
                    'Standort für die Gebetszeiten (Koordinaten und Provinzname), nur wenn du diese Funktion nutzt',
                    'Der Starttag deiner kostenlosen Testphase und das Ablaufdatum deines Abos',
                ],
            ]),
            ('Standort', [
                'Der Standort wird nur für die Gebets-Gewohnheit abgefragt, wenn du es möchtest und erlaubst, und nur bei geöffneter App. Die Gebetszeiten werden auf dem Telefon berechnet; deine Provinz wird in einer Offline-Liste auf dem Telefon gesucht (es findet keine Adressabfrage statt). Dein Standort wird an keinen Server gesendet. Du kannst die Berechtigung jederzeit in den Einstellungen deines Telefons widerrufen.',
            ]),
            ('Mitteilungen', [
                'Erinnerungen und Gebetszeit-Hinweise sind lokale Mitteilungen, die auf dem Telefon selbst geplant werden. Für Mitteilungen werden weder ein Server noch eine Gerätekennung verwendet.',
            ]),
            ('Abo und Zahlung', [
                'Das Abo wird über den Apple App Store oder Google Play abgeschlossen. Wir sehen deine Zahlungsdaten nicht; die Zahlung wickeln Apple bzw. Google ab, und es gelten deren Datenschutzbestimmungen. Aus dem Store-Eintrag auf deinem Telefon erfährt die App nur, ob dein Abo aktiv ist und bis wann es gilt.',
            ]),
            ('App-Updates', [
                'Um Fehlerbehebungen und Verbesserungen zu erhalten, fragt die App beim Öffnen den Update-Server von Expo (650 Industries, Inc.), ob eine neue Version verfügbar ist. Diese Anfrage enthält nur technische Angaben: die App-Version, die Plattform (iOS/Android), den Update-Kanal und eine zufällig erzeugte Kennung dieser Installation. Deine Gewohnheitsdaten, dein Standort und persönliche Angaben werden nicht gesendet. Wie bei jeder Internetverbindung kann deine IP-Adresse für diesen Server sichtbar sein.',
                'Lässt sich ein Update auf dem Telefon nicht öffnen, enthält die nächste Anfrage zusätzlich die Kennungen der fehlgeschlagenen Updates und den kurzen technischen Text des letzten Fehlers, der das Öffnen der App verhindert hat. Expo verarbeitet diese Angaben in unserem Auftrag: Es zählt, wie viele Installationen ein Update erreicht hat und bei wie vielen es sich nicht öffnen ließ, und wählt bei einer schrittweisen Verteilung aus, welche Installationen das Update erhalten. Diese Angaben werden nicht für Werbung verwendet und nicht mit Daten anderer Apps zusammengeführt.',
            ]),
            ('Backups', [
                'Wenn die Backup-Funktion deines Telefons (iCloud-Backup, Android-Sicherung) aktiviert ist, können die Daten der App in die Sicherung des Betriebssystems aufgenommen werden. Diese Sicherungen verwalten Apple bzw. Google; wir haben keinen Zugriff darauf.',
            ]),
            ('Daten löschen', [
                'Du kannst eine Gewohnheit in der App archivieren oder endgültig löschen. Wenn du die App vom Telefon löschst, werden alle ihre Daten gelöscht. Auf iPhone und iPad kann ein kleiner Eintrag, der nur die Daten der Testphase enthält, im Schlüsselbund verbleiben, damit die Testphase nicht neu beginnt; er enthält keine persönlichen Angaben.',
            ]),
            ('Kinder', [
                'Die App erhebt von niemandem personenbezogene Daten, auch nicht von Kindern.',
            ]),
            ('Änderungen', [
                'Wenn sich diese Erklärung ändert, wird die aktuelle Fassung auf dieser Seite veröffentlicht und das Datum oben angepasst.',
            ]),
        ],
        'contact': 'Kontakt',
        'contact_pending': 'Eine Kontaktadresse wird in Kürze auf dieser Seite ergänzt.',
        'contact_text': 'Für Fragen und Feedback:',
        'support_lead': 'Häufige Fragen zu Lean Habit.',
        'faq': [
            ('Wie funktioniert die kostenlose Testphase?',
             'Ab dem Tag, an dem du die App zum ersten Mal öffnest, kannst du 14 Tage lang alle Funktionen nutzen, ohne Bestätigung und ohne Zahlungsdaten. Danach brauchst du ein Jahresabo, um weiterzumachen. Deine Daten werden nach der Testphase nicht gelöscht; mit einem Abo machst du dort weiter, wo du aufgehört hast.'),
            ('Wie kündige ich mein Abo?',
             'iPhone und iPad: Einstellungen → dein Name → Abonnements → Lean Habit. Android: Google Play → Profil → Zahlungen und Abos → Abos. Wenn du mindestens 24 Stunden vor dem Verlängerungsdatum kündigst, wird das nächste Jahr nicht berechnet.'),
            ('Ich habe ein neues Telefon. Wie bekomme ich mein Abo zurück?',
             'Öffne in der App Einstellungen → Abo → Abo-Bildschirm öffnen → Käufe wiederherstellen. Du musst nur mit derselben Apple-ID bzw. demselben Google-Konto angemeldet sein.'),
            ('Werden meine Daten auf ein neues Telefon übertragen?',
             'Deine Daten liegen nur auf dem Telefon; es gibt kein Konto und keine Cloud-Synchronisierung. Wenn du das neue Telefon aus einer Sicherung des alten einrichtest (iCloud oder Android-Sicherung), werden die Daten in der Regel mit übernommen.'),
            ('Wie werden die Gebetszeiten berechnet?',
             'Sie werden auf dem Telefon für deinen Standort berechnet, nach der Methode des türkischen Präsidiums für Religionsangelegenheiten (Diyanet). Ohne Standortzugriff verwendet die App die Zeiten einer voreingestellten Stadt.'),
        ],
        'languages': 'Sprachen',
    },
    'fr': {
        'tagline': 'Un suivi d’habitudes et de concentration tout simple.',
        'privacy': 'Politique de confidentialité',
        'support': 'Assistance',
        'updated': 'Dernière mise à jour',
        'privacy_lead': 'Lean Habit est une application pour suivre tes habitudes et ta concentration. En bref&nbsp;: <strong>nous ne collectons pas tes données personnelles.</strong> Pas de compte, pas de serveur, pas de publicité ni de pistage, et personne n’analyse ton utilisation. Tout ce que tu saisis reste sur ton téléphone.',
        'privacy_sections': [
            ('Ce qui est enregistré sur ton téléphone', [
                'Les éléments suivants sont conservés uniquement sur ton appareil, dans l’espace de stockage de l’application&nbsp;; ils ne sont envoyés ni à nous ni à des tiers&nbsp;:',
                [
                    'Tes habitudes, les enregistrements et heures de réalisation, les quantités, les réglages de rappel et les archives',
                    'Un résumé quotidien de tes sessions Focus',
                    'Ton humeur du jour (Bof / Bien / Super) et les objectifs du jour adaptés en conséquence',
                    'Les réglages (langue, thème, son de fin, position du bouton)',
                    'La position pour les horaires de prière (coordonnées et nom de la province), seulement si tu utilises cette fonction',
                    'Le jour de début de ton essai gratuit et la date d’expiration de ton abonnement',
                ],
            ]),
            ('Localisation', [
                'La position n’est lue que pour l’habitude de prière, quand tu le demandes et l’autorises, et seulement lorsque l’application est ouverte. Les horaires de prière sont calculés sur le téléphone&nbsp;; ta province est trouvée dans une liste hors ligne sur le téléphone (aucune recherche d’adresse). Ta position n’est envoyée à aucun serveur. Tu peux retirer l’autorisation à tout moment dans les réglages du téléphone.',
            ]),
            ('Notifications', [
                'Les rappels et les alertes d’horaires de prière sont des notifications locales programmées sur le téléphone lui-même. Aucun serveur ni identifiant d’appareil n’est utilisé pour les envoyer.',
            ]),
            ('Abonnement et paiement', [
                'L’abonnement s’achète via l’App Store d’Apple ou Google Play. Nous ne voyons jamais tes informations de paiement&nbsp;; le paiement est traité par Apple ou Google, dont les politiques de confidentialité s’appliquent. À partir de l’enregistrement de la boutique sur ton téléphone, l’application apprend seulement si ton abonnement est actif et jusqu’à quand il est valable.',
            ]),
            ('Mises à jour de l’application', [
                'Pour recevoir des corrections et des améliorations, l’application demande à l’ouverture au serveur de mises à jour d’Expo (650 Industries, Inc.) si une nouvelle version est disponible. Cette requête ne contient que des informations techniques&nbsp;: la version de l’application, la plateforme (iOS/Android), le canal de mise à jour et un identifiant généré aléatoirement pour cette installation. Tes données d’habitudes, ta position et tes informations personnelles ne sont pas envoyées. Comme pour toute connexion à Internet, ton adresse IP peut être visible par ce serveur.',
                'Si une mise à jour ne s’ouvre pas sur le téléphone, la requête suivante contient aussi les identifiants des mises à jour en échec et le court texte technique de la dernière erreur qui a empêché l’application de s’ouvrir. Expo traite ces informations pour notre compte&nbsp;: il compte combien d’installations une mise à jour a atteintes et combien n’ont pas pu l’ouvrir, et choisit quelles installations la reçoivent lors d’un déploiement progressif. Ces informations ne servent pas à la publicité et ne sont pas combinées avec les données d’autres applications.',
            ]),
            ('Sauvegardes', [
                'Si la fonction de sauvegarde de ton téléphone (sauvegarde iCloud, sauvegarde Android) est activée, les données de l’application peuvent être incluses dans la sauvegarde du système. Ces sauvegardes sont gérées par Apple ou Google&nbsp;; nous n’y avons pas accès.',
            ]),
            ('Supprimer tes données', [
                'Tu peux archiver une habitude ou la supprimer définitivement dans l’application. Supprimer l’application du téléphone efface toutes ses données. Sur iPhone et iPad, un petit enregistrement contenant uniquement les dates de l’essai gratuit peut rester dans le trousseau afin que l’essai ne recommence pas&nbsp;; il ne contient aucune information personnelle.',
            ]),
            ('Enfants', [
                'L’application ne collecte de données personnelles auprès de personne, enfants compris.',
            ]),
            ('Modifications', [
                'Si cette politique change, la version à jour sera publiée sur cette page et la date ci-dessus sera modifiée.',
            ]),
        ],
        'contact': 'Contact',
        'contact_pending': 'Une adresse de contact sera bientôt ajoutée à cette page.',
        'contact_text': 'Pour toute question ou suggestion&nbsp;:',
        'support_lead': 'Questions fréquentes sur Lean Habit.',
        'faq': [
            ('Comment fonctionne l’essai gratuit&nbsp;?',
             'Pendant 14 jours à partir du jour où tu ouvres l’application pour la première fois, tu peux utiliser toutes les fonctions sans confirmation ni informations de paiement. Ensuite, un abonnement annuel est nécessaire pour continuer. Tes données ne sont pas supprimées à la fin de l’essai&nbsp;; une fois abonné, tu reprends là où tu t’étais arrêté.'),
            ('Comment résilier mon abonnement&nbsp;?',
             'iPhone et iPad&nbsp;: Réglages → ton nom → Abonnements → Lean Habit. Android&nbsp;: Google Play → profil → Paiements et abonnements → Abonnements. Si tu résilies au moins 24&nbsp;heures avant la date de renouvellement, l’année suivante ne te sera pas facturée.'),
            ('J’ai changé de téléphone. Comment récupérer mon abonnement&nbsp;?',
             'Dans l’application, va dans Réglages → Abonnement → Ouvrir l’écran d’abonnement → Restaurer les achats. Il suffit d’être connecté avec le même identifiant Apple ou le même compte Google.'),
            ('Mes données sont-elles transférées sur un nouveau téléphone&nbsp;?',
             'Tes données sont conservées uniquement sur le téléphone&nbsp;; il n’y a ni compte ni synchronisation dans le cloud. Si tu configures ton nouveau téléphone à partir d’une sauvegarde de l’ancien (iCloud ou sauvegarde Android), les données suivent généralement.'),
            ('Comment les horaires de prière sont-ils calculés&nbsp;?',
             'Ils sont calculés sur le téléphone pour ta position, selon la méthode de la Présidence des affaires religieuses de Turquie (Diyanet). Sans accès à la position, l’application utilise les horaires d’une ville par défaut.'),
        ],
        'languages': 'Langues',
    },
    'ar': {
        'tagline': 'متتبّع بسيط للعادات والتركيز.',
        'privacy': 'سياسة الخصوصية',
        'support': 'الدعم',
        'updated': 'آخر تحديث',
        'privacy_lead': 'Lean Habit تطبيق لتتبّع العادات والتركيز. باختصار: <strong>لا نجمع بياناتك الشخصية.</strong> لا يوجد حساب ولا خادم ولا إعلانات ولا تتبّع، ولا يُحلَّل استخدامك للتطبيق. كل ما تُدخله يبقى على هاتفك فقط.',
        'privacy_sections': [
            ('ما يُحفظ على هاتفك', [
                'تُحفظ البيانات التالية على جهازك فقط، داخل مساحة التخزين الخاصة بالتطبيق، ولا تُرسل إلينا ولا إلى أي طرف ثالث:',
                [
                    'عاداتك وسجلات إنجازها وأوقاتها والكميات وإعدادات التذكير والأرشيف',
                    'ملخص يومي لجلسات التركيز',
                    'حالتك المزاجية اليومية التي تختارها (لا بأس / بخير / رائع) والأهداف اليومية المعدّلة بناءً عليها',
                    'الإعدادات (اللغة، المظهر، صوت الانتهاء، موضع الزر)',
                    'الموقع لحساب مواقيت الصلاة (الإحداثيات واسم المحافظة)، فقط إذا استخدمت هذه الميزة',
                    'يوم بدء الفترة التجريبية المجانية وتاريخ انتهاء اشتراكك',
                ],
            ]),
            ('الموقع', [
                'لا يُقرأ الموقع إلا لعادة الصلاة، عندما تطلب ذلك وتسمح به، وأثناء فتح التطبيق فقط. تُحسب مواقيت الصلاة على الهاتف، ويُعثر على محافظتك من قائمة غير متصلة بالإنترنت على الهاتف (دون أي بحث عن العنوان). لا يُرسل موقعك إلى أي خادم. يمكنك سحب الإذن في أي وقت من إعدادات هاتفك.',
            ]),
            ('الإشعارات', [
                'التذكيرات وتنبيهات مواقيت الصلاة إشعارات محلية تُجدول على الهاتف نفسه. لا يُستخدم أي خادم أو معرّف للجهاز لإرسالها.',
            ]),
            ('الاشتراك والدفع', [
                'يُشترى الاشتراك عبر App Store من Apple أو Google Play. لا نرى بيانات الدفع الخاصة بك؛ تعالج Apple أو Google عملية الدفع وتسري سياسات الخصوصية الخاصة بهما. ومن سجل المتجر على هاتفك يعرف التطبيق فقط ما إذا كان اشتراكك فعّالًا وحتى متى يسري.',
            ]),
            ('تحديثات التطبيق', [
                'للحصول على إصلاحات الأخطاء والتحسينات، يسأل التطبيق عند فتحه خادم التحديثات التابع لـ Expo (650 Industries, Inc.) عمّا إذا كان هناك إصدار جديد. يتضمن هذا الطلب معلومات تقنية فقط: إصدار التطبيق، والمنصة (iOS/Android)، وقناة التحديث، ومعرّفًا عشوائيًا خاصًا بهذا التثبيت. لا تُرسل بيانات عاداتك ولا موقعك ولا معلوماتك الشخصية. وكما في أي اتصال بالإنترنت، قد يكون عنوان IP الخاص بك مرئيًا لهذا الخادم.',
                'إذا تعذّر فتح تحديث على الهاتف، يتضمن الطلب التالي أيضًا معرّفات التحديثات التي فشلت والنص التقني القصير لآخر خطأ منع التطبيق من الفتح. تعالج Expo هذه المعلومات نيابةً عنا: تحسب عدد التثبيتات التي وصل إليها التحديث وعدد التي تعذّر فيها فتحه، وتختار التثبيتات التي تتلقى التحديث عند التوزيع التدريجي. لا تُستخدم هذه المعلومات للإعلانات ولا تُدمج مع بيانات تطبيقات أخرى.',
            ]),
            ('النسخ الاحتياطي', [
                'إذا كانت ميزة النسخ الاحتياطي في هاتفك مفعّلة (نسخ iCloud الاحتياطي أو نسخ Android الاحتياطي)، فقد تُضمَّن بيانات التطبيق في النسخة الاحتياطية لنظام التشغيل. تدير Apple أو Google هذه النسخ، ولا يمكننا الوصول إليها.',
            ]),
            ('حذف بياناتك', [
                'يمكنك أرشفة عادة أو حذفها نهائيًا من داخل التطبيق. حذف التطبيق من الهاتف يحذف جميع بياناته. على iPhone وiPad قد يبقى في سلسلة المفاتيح سجل صغير يحتوي على تواريخ الفترة التجريبية فقط، كي لا تبدأ الفترة التجريبية من جديد؛ ولا يحتوي على أي معلومات شخصية.',
            ]),
            ('الأطفال', [
                'لا يجمع التطبيق بيانات شخصية من أي أحد، بمن في ذلك الأطفال.',
            ]),
            ('التغييرات', [
                'إذا تغيّرت هذه السياسة فستُنشر النسخة المحدّثة في هذه الصفحة ويتغيّر التاريخ أعلاه.',
            ]),
        ],
        'contact': 'التواصل',
        'contact_pending': 'سيُضاف عنوان للتواصل إلى هذه الصفحة قريبًا.',
        'contact_text': 'للأسئلة والملاحظات:',
        'support_lead': 'أسئلة شائعة حول Lean Habit.',
        'faq': [
            ('كيف تعمل الفترة التجريبية المجانية؟',
             'لمدة 14 يومًا من أول يوم تفتح فيه التطبيق، يمكنك استخدام جميع الميزات دون أي تأكيد أو بيانات دفع. بعد ذلك يلزم اشتراك سنوي للمتابعة. لا تُحذف بياناتك عند انتهاء الفترة التجريبية؛ وبعد الاشتراك تكمل من حيث توقفت.'),
            ('كيف ألغي اشتراكي؟',
             'iPhone وiPad: الإعدادات ← اسمك ← الاشتراكات ← Lean Habit. Android: ‏Google Play ← الملف الشخصي ← الدفعات والاشتراكات ← الاشتراكات. إذا ألغيت قبل موعد التجديد بـ24 ساعة على الأقل فلن يُخصم مبلغ السنة التالية.'),
            ('غيّرت هاتفي، فكيف أستعيد اشتراكي؟',
             'في التطبيق: الإعدادات ← الاشتراك ← فتح شاشة الاشتراك ← استعادة المشتريات. يكفي أن تكون مسجّلًا الدخول بنفس Apple ID أو حساب Google.'),
            ('هل تنتقل بياناتي إلى هاتف جديد؟',
             'تُحفظ بياناتك على الهاتف فقط؛ لا يوجد حساب ولا مزامنة سحابية. إذا أعددت هاتفك الجديد من نسخة احتياطية للهاتف القديم (iCloud أو نسخ Android الاحتياطي) فعادةً ما تنتقل البيانات معها.'),
            ('كيف تُحسب مواقيت الصلاة؟',
             'تُحسب على الهاتف حسب موقعك وفق طريقة رئاسة الشؤون الدينية التركية (ديانت). إذا لم تسمح بالوصول إلى الموقع، يستخدم التطبيق مواقيت مدينة افتراضية.'),
        ],
        'languages': 'اللغات',
    },
}

# Uygulama ikonu (C2), uygulama deposundaki scripts/icon/mark.js ile üretildi; sayfaya gömülüdür, dış kaynak yok.
ICON_SVG = '<svg aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" width="28" height="28"><defs><linearGradient id="g4" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#14705A"/><stop offset="1" stop-color="#062A24"/></linearGradient><radialGradient id="h5" cx=".25" cy=".12" r=".8"><stop offset="0" stop-color="#fff" stop-opacity="0.16"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient><clipPath id="c6"><rect width="1024" height="1024" rx="228"/></clipPath><filter id="s7" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="0" dy="14" stdDeviation="18" flood-color="#001510" flood-opacity="0.35"/></filter><linearGradient id="l0" gradientUnits="userSpaceOnUse" x1="290" y1="800" x2="730" y2="360"><stop offset="0" stop-color="#9FEBC9"/><stop offset="1" stop-color="#FFFFFF"/></linearGradient><linearGradient id="l1" gradientUnits="userSpaceOnUse" x1="450" y1="660" x2="772" y2="300"><stop offset="0" stop-color="#5EE6A2"/><stop offset="1" stop-color="#DDFF7E"/></linearGradient><linearGradient id="l2" gradientUnits="userSpaceOnUse" x1="360" y1="180" x2="640" y2="330"><stop offset="0" stop-color="#C6F77E"/><stop offset="1" stop-color="#4FD98F"/></linearGradient><linearGradient id="l3" gradientUnits="userSpaceOnUse" x1="560" y1="330" x2="620" y2="380"><stop offset="0" stop-color="#FFC65C"/><stop offset="1" stop-color="#FF8A3D"/></linearGradient></defs><g clip-path="url(#c6)"><rect width="1024" height="1024" fill="url(#g4)"/><rect width="1024" height="1024" fill="url(#h5)"/><g filter="url(#s7)"><path d="M721.2 506.8A228 228 0 1 1 414.6 350.6" fill="none" stroke="url(#l0)" stroke-width="90" stroke-linecap="round"/><path d="M539.6 337.5A228 228 0 0 1 646.6 387.3" fill="none" stroke="url(#l3)" stroke-width="90" stroke-linecap="butt"/><path d="M470 620C470 540 512 430 486 316" fill="none" stroke="#5FDB98" stroke-width="30" stroke-linecap="round"/><path d="M486 322C515.1 240.3 443.3 182.2 360 180C352.3 263 401.4 341.2 486 322Z" fill="url(#l2)"/><path d="M470.9 305Q429.8 244.9 382.7 205.6" fill="none" stroke="rgba(255,255,255,.4)" stroke-width="9" stroke-linecap="round"/><path d="M490 300C549.6 328 606.9 277.3 622 214C557.9 202.3 488.5 234.2 490 300Z" fill="url(#l2)"/><path d="M505.8 289.7Q559.7 262.6 598.2 229.5" fill="none" stroke="rgba(255,255,255,.4)" stroke-width="9" stroke-linecap="round"/><path d="M374 548L466 640" fill="none" stroke="url(#l1)" stroke-width="80" stroke-linecap="round"/><path d="M495.7 666.8Q624.9 475.4 780.9 308L763.1 292Q586.3 440.6 436.3 613.2Z" fill="url(#l1)"/><circle cx="772" cy="300" r="12" fill="url(#l1)"/></g></g></svg>'
FAVICON = 'data:image/svg+xml,' + quote(ICON_SVG)

CSS = """
:root{--bg:#F2F4EF;--surface:#FFFFFF;--text:#17262B;--muted:#677A80;--line:#DCE2DC;--accent:#127A5B;color-scheme:light dark}
@media (prefers-color-scheme:dark){:root{--bg:#0F1618;--surface:#1A2326;--text:#EAF0EC;--muted:#8FA0A5;--line:#2A363A;--accent:#22A579}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--text);font:16px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,"Noto Sans","Noto Sans Arabic",sans-serif;-webkit-text-size-adjust:100%}
a{color:var(--accent)}
.wrap{max-width:720px;margin:0 auto;padding:20px 16px 48px}
header{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:8px 16px;margin-bottom:24px}
.brand{display:inline-flex;align-items:center;gap:10px;font-weight:800;font-size:18px;color:var(--text);text-decoration:none}
.brand svg{width:28px;height:28px;flex:none}
.langs{display:flex;flex-wrap:wrap;gap:6px}
.langs a{font-size:14px;text-decoration:none;color:var(--muted);padding:4px 10px;border-radius:999px;background:var(--surface)}
.langs a[aria-current]{background:var(--text);color:var(--bg)}
h1{font-size:30px;line-height:1.2;letter-spacing:-.5px;margin:0 0 6px}
h2{font-size:19px;margin:28px 0 6px}
.updated{color:var(--muted);font-size:14px;margin:0 0 18px}
.lead{font-size:17px}
.card{background:var(--surface);border-radius:18px;padding:4px 20px 16px;margin-top:20px}
ul{padding-inline-start:22px}
li{margin:4px 0}
details{border-top:1px solid var(--line);padding:12px 0}
details:first-of-type{border-top:0}
summary{font-weight:700;cursor:pointer}
details p{margin:8px 0 0}
.list{display:grid;gap:10px;margin-top:20px}
.list .row{background:var(--surface);border-radius:14px;padding:12px 16px;display:flex;flex-wrap:wrap;gap:6px 14px;align-items:baseline}
.list .name{font-weight:700;min-width:84px}
footer{margin-top:36px;color:var(--muted);font-size:14px}
footer a{color:var(--muted)}
"""


def page(lang: str, title: str, body: str, depth: int, here: str) -> str:
    """here: 'privacy' | 'support' | '' (kök). depth: köke kaç klasör yukarı."""
    up = '../' * depth
    c = CONTENT[lang]
    langs = ''.join(
        f'<a href="{up}{l}/{here}/" hreflang="{l}" lang="{l}"{" aria-current=\"page\"" if l == lang else ""}>{NAMES[l]}</a>'
        for l in LANGS
    ) if here else ''
    nav = f'<nav class="langs" aria-label="{c["languages"]}">{langs}</nav>' if langs else ''
    footer = (
        f'<footer><a href="{up}{lang}/privacy/">{c["privacy"]}</a> · <a href="{up}{lang}/support/">{c["support"]}</a></footer>'
        if here else ''
    )
    direction = 'rtl' if lang == 'ar' else 'ltr'
    return f"""<!doctype html>
<html lang="{lang}" dir="{direction}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="icon" href="{FAVICON}">
<style>{CSS}</style>
</head>
<body>
<div class="wrap">
<header><a class="brand" href="{up}">{ICON_SVG}<span>Lean Habit</span></a>{nav}</header>
<main>
{body}
</main>
{footer}
</div>
</body>
</html>
"""


def blocks(items) -> str:
    out = []
    for x in items:
        if isinstance(x, list):
            out.append('<ul>' + ''.join(f'<li>{i}</li>' for i in x) + '</ul>')
        else:
            out.append(f'<p>{x}</p>')
    return '\n'.join(out)


def contact(c) -> str:
    if CONTACT_EMAIL:
        text = f'{c["contact_text"]} <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a>'
    else:
        text = c['contact_pending']
    return f'<h2>{c["contact"]}</h2>\n<p>{text}</p>'


def privacy(lang: str) -> str:
    c = CONTENT[lang]
    sections = '\n'.join(f'<h2>{h}</h2>\n{blocks(b)}' for h, b in c['privacy_sections'])
    body = f"""<h1>{c['privacy']}</h1>
<p class="updated">{c['updated']}: {UPDATED[lang]}</p>
<p class="lead">{c['privacy_lead']}</p>
{sections}
{contact(c)}"""
    return page(lang, f"{c['privacy']} · Lean Habit", body, 2, 'privacy')


def support(lang: str) -> str:
    c = CONTENT[lang]
    faq = '\n'.join(f'<details open><summary>{q}</summary><p>{a}</p></details>' for q, a in c['faq'])
    body = f"""<h1>{c['support']}</h1>
<p class="lead">{c['support_lead']}</p>
<div class="card">
{faq}
</div>
{contact(c)}"""
    return page(lang, f"{c['support']} · Lean Habit", body, 2, 'support')


def index() -> str:
    rows = '\n'.join(
        f'<div class="row" lang="{l}" dir="{"rtl" if l == "ar" else "ltr"}"><span class="name">{NAMES[l]}</span>'
        f'<a href="{l}/privacy/">{CONTENT[l]["privacy"]}</a><a href="{l}/support/">{CONTENT[l]["support"]}</a></div>'
        for l in LANGS
    )
    body = f"""<h1>Lean Habit</h1>
<p class="lead">{CONTENT['tr']['tagline']}<br><span lang="en">{CONTENT['en']['tagline']}</span></p>
<div class="list">
{rows}
</div>"""
    return page('tr', 'Lean Habit', body, 0, '')


def write(path: Path, html: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(html, encoding='utf-8')


if __name__ == '__main__':
    write(ROOT / 'index.html', index())
    for l in LANGS:
        write(ROOT / l / 'privacy' / 'index.html', privacy(l))
        write(ROOT / l / 'support' / 'index.html', support(l))
    (ROOT / '.nojekyll').write_text('', encoding='utf-8')
    print('Sayfalar üretildi:', ', '.join(LANGS))
