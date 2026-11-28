# Remote Fishing

Pesca in **World of Warcraft: Forever** dal telefono: vedi il gioco, lanci e tiri
la lenza con un pulsante, anche dal divano.

- **RemoteFishing.exe** (PC Windows): trasmette al telefono la zona dello schermo
  scelta nell'addon e preme i tasti tramite un controller Xbox virtuale.
- **Addon Remote Fishing** (in gioco): nasconde l'interfaccia, mostra borse, loot,
  timer e barra di lancio nell'area visibile sul telefono.
- **Telefono Android**: pagina web (installabile come app) con il video e il
  pulsante LANCIA / TIRA.

> Guida in versione telefono: <https://palla312.github.io/RemoteFishing/guida/>

---

## 1. Cosa serve

- PC con **Windows 10 o 11** e WoW: Forever.
- Telefono **Android** collegato allo **stesso Wi-Fi** del PC.
- Circa 10 minuti per la prima configurazione.

## 2. Installa sul PC

1. Scarica **[RemoteFishing.exe](download/RemoteFishing.exe)** e
   **[l'addon](download/RemoteFishing-Addon.zip)**.
2. Chiudi WoW. Estrai la cartella `RemoteFishing` dello zip dell'addon in
   `World of Warcraft\_forever_\Interface\AddOns\`.
3. Avvia **RemoteFishing.exe** con doppio clic.

    - "Windows ha protetto il PC": *Ulteriori informazioni* → *Esegui comunque*
      (l'exe non è firmato digitalmente).
    - Al primo avvio propone di installare il driver del controller virtuale
      (**ViGEmBus**): premi Invio e conferma i permessi di amministratore.
    - Se Windows chiede l'accesso alla rete: consenti **solo le reti private**.

4. Lascia aperta la finestra nera: mostra il codice QR per il telefono.

## 3. Configura WoW (una volta sola)

L'app preme due comandi del controller:

| Pulsante sul telefono | Cosa preme | Cosa deve fare in WoW |
|---|---|---|
| **LANCIA** | tiene **RT** e preme **X** | lancia **Pesca** |
| **TIRA** | preme **X** | **Interagisci**: raccoglie il galleggiante |

### 3.1 Attiva il gamepad
**Esc** → **Opzioni** → **Gameplay** → **Gamepad** → attiva l'interfaccia gamepad
(*Gamepad UI*). Il controller virtuale è un normale controller Xbox: WoW lo vede
appena RemoteFishing.exe è aperto.

### 3.2 Metti Pesca su RT + X
Tenendo premuto **RT** le face button usano la barra "RT": lo slot **RT + X** deve
contenere **Pesca**.

1. Apri il libro degli incantesimi, scheda **Professioni**, e seleziona **Pesca**.
2. Premi **X** (*Assegna alla barra delle azioni*).
3. Tieni premuto **RT** e premi **X**: Pesca va in quello slot.

Con mouse e tastiera puoi anche trascinare Pesca nello slot che la barra gamepad
mostra come RT + X.

### 3.3 Interagisci con X (per tirare)
- **X** è già *Interagisci* nella configurazione predefinita del gamepad: non
  assegnarci altro.
- Opzioni → **Controlli** → attiva **Tasto Interagisci** (*Enable Interact Key*)
  se presente.
- **Nessun bersaglio selezionato** mentre peschi: Interagisci va prima al
  bersaglio (NPC) e solo dopo al galleggiante. Premi Esc per toglierlo.
- Se il galleggiante cade lontano e TIRA non lo prende, allarga la portata
  scrivendo in chat: `/console SoftTargetInteractRange 30`

### 3.4 Altre opzioni consigliate
- Opzioni → Controlli → **Bottino automatico** (*Auto Loot*): **indispensabile**,
  dal telefono non puoi cliccare la finestra del bottino.
- Opzioni → Grafica → modalità **Schermo intero (in finestra)** o finestra.
- Opzioni → Grafica → **Max Background FPS** almeno 30, per vedere bene il
  galleggiante con WoW in secondo piano.
- Opzioni → Audio → **Abilita audio in background**, se vuoi sentire lo splash
  sul telefono (pulsante Audio nell'app).

## 4. Configura l'addon

1. In gioco scrivi `/rf settings`: il rettangolo verde è l'area visibile sul
   telefono.
2. Scegli il formato del tuo telefono (es. *20:9 Verticale*). Se non sai quale,
   lo indica l'app sul telefono (⚙ → Ritaglio).
3. Trascina gli elementi dove ti servono: **tienili sopra il quarto inferiore**,
   in verticale lì c'è il pulsante LANCIA/TIRA.
4. **Salva**. Se hai cambiato formato, accetta *Ricarica ora*: serve all'exe per
   leggere il nuovo ritaglio.
5. Scrivi `/rf` per attivare l'HUD da pesca (`/rf off` per tornare normale).

## 5. Collega il telefono

1. Inquadra il QR mostrato da RemoteFishing.exe.
2. Se il browser chiede **"accedere ai dispositivi della rete locale"**: *Consenti*.
3. Se la pagina dice che il PC non è raggiungibile, dai al browser il permesso
   Android **Dispositivi nelle vicinanze**:
   Impostazioni → App → *(il tuo browser)* → Autorizzazioni →
   **Dispositivi nelle vicinanze** → *Consenti*. La pagina riprova da sola.
4. **Connessione sicura (consigliata)**: la pagina guida l'installazione del
   certificato del PC. Confronta l'impronta SHA-256 con quella nella finestra
   dell'exe prima di installarlo.
5. **Installa l'app**: ⚙ → App → *Installa come app*. Da quel momento apri
   Remote Fishing dall'icona, a schermo intero, senza QR.

## 6. Pesca

1. Equipaggia la canna, mettiti davanti all'acqua.
2. Premi **LANCIA** (turchese): parte la barra di lancio.
3. Quando il galleggiante affonda premi **TIRA** (oro).
4. Vibrazioni: breve = lancio, doppia = recupero, lunga = comando **non** inviato.
5. Se lo stato si sfasa (lancio fallito in gioco): **tieni premuto il pulsante**
   ~1 secondo per invertire LANCIA/TIRA senza inviare nulla.

WoW può restare **dietro ad altre finestre** (non ridotto a icona).

## 7. Problemi comuni

| Problema | Soluzione |
|---|---|
| Il QR apre la pagina d'errore del browser | Permesso *Dispositivi nelle vicinanze* al browser (punto 5.3), stesso Wi-Fi, nessuna VPN (in Edge: disattiva *Secure Network*) |
| LANCIA non lancia | Pesca non è su RT + X (3.2), oppure il gamepad non è attivo (3.1) |
| TIRA non raccoglie | Togli il bersaglio, allarga la portata (3.3), tira solo dopo l'affondata |
| Lancia ma poi "TIRA" è sfasato | Tieni premuto il pulsante per invertire lo stato |
| Bande nere sul telefono | ⚙ → Ritaglio indica le proporzioni da impostare nell'addon |
| "WoW è ridotto a icona" | Ripristina la finestra: può stare dietro ad altre |
| Con WoW in secondo piano i comandi non arrivano | WoW potrebbe accettare il controller solo in primo piano: segnalalo |
| Il pulsante dà vibrazione lunga | "Controller virtuale non disponibile": riavvia l'exe e accetta l'installazione di ViGEmBus |

## Privacy e sicurezza

- Tutto resta sulla rete di casa: nessun server esterno riceve video o comandi.
- La pagina aperta dal QR (questo sito) è statica: IP e token del PC stanno dopo
  `#` nell'indirizzo, che il browser non invia mai a GitHub.
- Non condividere il QR né la cartella `%LOCALAPPDATA%\RemoteFishing`.
- Compatibilità con i termini di Blizzard non garantita: l'app preme un comando
  per ogni tocco, non automatizza la pesca.
