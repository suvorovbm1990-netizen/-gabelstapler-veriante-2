import random
from pathlib import Path
import streamlit as st

st.set_page_config(
    page_title="Gabelstapler - Variante 2", page_icon="🚜", layout="centered"
)

BASE_DIR = Path(__file__).parent

# Данные викторины для Варианта 2
QUESTIONS = [
    {
        "question": "1. Dürfen Sie eine Gitterbox mit hochgestellten Gabelzinken transportieren?",
        "image": "v2_q1_gitterbox_hoch.jpg",
        "choices": [
            "a) Ja, nur bei geringer Geschwindigkeit, wenn die Durchfahrt sonst zu eng ist;",
            "b) Nur in Ausnahmefällen, wenn nichts im Wege steht;",
            "c) Nur auf gut befestigten Verkehrswegen;",
            "d) Nein;",
            "e) Ja, wenn die Last nicht herunterfallen kann.",
        ],
        "correct": ["d) Nein;"],
    },
    {
        "question": "2. Sie wollen eine Last transportieren, die wesentlich länger ist, als die Gabeln Ihres Gabelstaplers. Dürfen Sie die Gabeln verlängern?",
        "choices": [
            "a) Nein, das ist grundsätzlich nicht erlaubt;",
            "b) Nein, Gabelverlängerungen (Gabelschuhe) müssen angeschweißt werden und das darf nur der Hersteller;",
            "c) Ja, mit entsprechend stabilen Holzbohlen oder Eisenträgern, ich muss aber die veränderte Kippgrenze berücksichtigen;",
            "d) Ja, mit Gabelverlängerungen (Gabelschuhe), ich muss aber den Lastschwerpunktabstand und das Eigengewicht berücksichtigen.",
        ],
        "correct": [
            "d) Ja, mit Gabelverlängerungen (Gabelschuhe), ich muss aber den Lastschwerpunktabstand und das Eigengewicht berücksichtigen."
        ],
    },
    {
        "question": "3. Warum soll ein Gabelstaplerfahrer festes Schuhwerk mit einer griffigen Sohle tragen?",
        "choices": [
            "a) Um in den unvermeidlichen Öllachen des Gabelstaplers nicht auszurutschen;",
            "b) Damit er auch im Winter bei Eis und Schnee immer sicher gehen kann;",
            "c) Um ein Abrutschen von den Pedalen auszuschließen;",
            "d) Damit er mit dem Fuß nicht ins Hubgerüst geraten kann;",
            "e) Beim Fahren eines Gabelstaplers ist festes Schuhwerk mit griffiger Sohle nicht notwendig, da hauptsächlich in der Halle gefahren wird.",
        ],
        "correct": ["c) Um ein Abrutschen von den Pedalen auszuschließen;"],
    },
    {
        "question": "4. Was muss der Fahrer eines Gabelstaplers beim Verlassen seines Fahrzeuges tun?",
        "choices": [
            "a) Feststellbremse anziehen;",
            "b) Gabelzinken anheben, damit sich niemand verletzen kann;",
            "c) Hubgerüst zurückneigen;",
            "d) Warnleuchte aufstellen;",
            "e) Schlüssel abziehen.",
        ],
        "correct": ["a) Feststellbremse anziehen;", "e) Schlüssel abziehen."],
    },
    {
        "question": "5. Sie wurden erfolgreich zum Gabelstaplerfahrer/in ausgebildet. Was benötigen Sie um im innerbetrieblichen Werkverkehr fahren zu dürfen?",
        "choices": [
            "a) Den Führerschein Klasse L;",
            "b) Ein Gesundheitszeugnis;",
            "c) Eine Unterweisung als Anschläger;",
            "d) Die schriftliche Beauftragung des Arbeitgebers;",
            "e) Einen Personalausweis.",
        ],
        "correct": ["d) Die schriftliche Beauftragung des Arbeitgebers;"],
    },
    {
        "question": "6. Welche Punkte treffen zu, wenn der Batterie-Entladeanzeiger eines Gabelstaplers (siehe Abbildung) eine Entladung auf unter 20 % anzeigt?",
        "image": "v2_q6_batterie.jpg",
        "choices": [
            "a) Der Gabelstapler muss dringend an die Ladestation;",
            "b) Kommt es zur einer Tiefentladung, verkürzt sich die Lebensdauer der Antriebsbatterie;",
            "c) Die Batterie ist kaputt und muss entsorgt werden;",
            "d) Die Anzeige ist defekt und muss erneuert werden.",
        ],
        "correct": [
            "a) Der Gabelstapler muss dringend an die Ladestation;",
            "b) Kommt es zur einer Tiefentladung, verkürzt sich die Lebensdauer der Antriebsbatterie;",
        ],
    },
    {
        "question": "7. Eine Euro-Palette mit einem Gewicht von 1000 kg soll gestapelt werden. Dürfen Sie das mit diesem Gabelstapler?",
        "image": "v2_q7_diagramm.jpg",
        "choices": [
            "a) Ja, aber nur bis 4 m Stapelhöhe;",
            "b) Ja, ohne Einschränkungen;",
            "c) Nein;",
            "d) Nein, Maximalgewicht 900 kg;",
            "e) Ja, aber nur bis 1600 mm Lastschwerpunktabstand.",
        ],
        "correct": ["a) Ja, aber nur bis 4 m Stapelhöhe;"],
    },
    {
        "question": "8. Unter welchen Voraussetzungen ist die Stapelung beladener Flachpaletten zulässig?",
        "choices": [
            "a) Wenn das Gut auf der Palette ausreichend tragfähig ist;",
            "b) Wenn die einzelne Palette maximal 0,75 m hoch beladen ist;",
            "c) Wenn das Gut auf der Palette stapelfähig ist;",
            "d) Wenn sich die Flachpaletten in ordnungsgemäßem Zustand befinden.",
        ],
        "correct": [
            "a) Wenn das Gut auf der Palette ausreichend tragfähig ist;",
            "c) Wenn das Gut auf der Palette stapelfähig ist;",
            "d) Wenn sich die Flachpaletten in ordnungsgemäßem Zustand befinden.",
        ],
    },
    {
        "question": "9. Wie sollte ein Gabelstapler abgestellt werden?",
        "choices": [
            "a) Mit auf den Boden abgesenkten Gabelzinkenspitzen;",
            "b) An einem Gefälle, wobei aber Unterlegklötze unter die Vorderreifen gelegt werden müssen;",
            "c) So, dass der übrige Verkehr nicht behindert wird und niemand über die Gabelzinken stolpern kann;",
            "d) So, dass sich die Tür vom Notausgang noch mindestens 35 cm öffnen lässt;",
            "e) Gabelstapler dürfen nur in gesonderten Räumen abgestellt werden.",
        ],
        "correct": [
            "a) Mit auf den Boden abgesenkten Gabelzinkenspitzen;",
            "c) So, dass der übrige Verkehr nicht behindert wird und niemand über die Gabelzinken stolpern kann;",
        ],
    },
    {
        "question": "10. Was ist zu tun, wenn Sie feststellen, dass der Bremsflüssigkeitsstand im Ausgleichsbehälter nicht vorschriftsmäßig ist?",
        "choices": [
            "a) Ohne Bedenken weiterfahren;",
            "b) Langsamer fahren, um nicht so viel bremsen zu müssen;",
            "c) Gabelstapler unverzüglich abstellen und die Betriebswerkstatt aufsuchen;",
            "d) Mit Motoröl auffüllen, da dadurch ein Flüssigkeitsverlust gestoppt wird;",
            "e) Mit Wasser auffüllen, dabei aber einen Metalltrichter verwenden, um elektrostatische Aufladungen zu vermeiden.",
        ],
        "correct": [
            "c) Gabelstapler unverzüglich abstellen und die Betriebswerkstatt aufsuchen;"
        ],
    },
    {
        "question": "11. Dürfen Schienenfahrzeuge von Gabelstaplern bewegt werden?",
        "choices": [
            "a) Ja, aber nur bis zur eine Geschwindigkeit von 6 km/h;",
            "b) Ja, wenn der Gabelstapler mit einem Sliphaken ausgerüstet ist;",
            "c) Ja, wenn der Gabelstapler zusammen mit einem Waggon-Rangiergerät benutzt wird;",
            "d) Ja, wenn ein zweiter Mann zum Bremsen zur Verfügung steht;",
            "e) Nein.",
        ],
        "correct": [
            "b) Ja, wenn der Gabelstapler mit einem Sliphaken ausgerüstet ist;",
            "c) Ja, wenn der Gabelstapler zusammen mit einem Waggon-Rangiergerät benutzt wird;",
        ],
    },
    {
        "question": "12. Sie wollen vier Gitterboxen übereinander stapeln. Drei sind leer, eine ist beladen. Wie stapeln Sie die Gitterboxen richtig?",
        "image": "v2_q12_gitterboxen.jpg",
        "choices": ["a) a)", "b) b)", "c) c)", "d) d)"],
        "correct": ["d) d)"],
    },
    {
        "question": "13. Warum darf ein Gabelstapler mit Fahrersitz nicht von außen bedient werden?",
        "choices": [
            "a) Der Motor kann überlastet werden;",
            "b) Der Fahrer hat nach vorne nicht genügend Sicht;",
            "c) Die Ladung könnte herabfallen;",
            "d) Die Kippgefahr ist besonders groß;",
            "e) Der Fahrer hat keine Gewalt über den Gabelstapler.",
        ],
        "correct": ["e) Der Fahrer hat keine Gewalt über den Gabelstapler."],
    },
    {
        "question": "14. Was muss gut lesbar an einem Gabelstapler (innerbetrieblicher Werkverkehr) angebracht sein?",
        "choices": [
            "a) Fabrikschild;",
            "b) Prüfplakette;",
            "c) Tragfähigkeitsdiagramm;",
            "d) Versicherungskennzeichen.",
        ],
        "correct": [
            "a) Fabrikschild;",
            "b) Prüfplakette;",
            "c) Tragfähigkeitsdiagramm;",
        ],
    },
    {
        "question": "15. Welche Bestimmungen und Anweisungen müssen Sie als Fahrer eines Gabelstaplers kennen?",
        "choices": [
            "a) Das Betriebsverfassungsgesetz (BVG);",
            "b) Die Bauvorschriften für Flurförderzeuge (BO FLFZ);",
            "c) Die Unfallverhütungsvorschriften (UVV);",
            "d) Die Betriebssicherheitsfreizeitverordnung (BetrSFV);",
            "e) Die Betriebsanweisungen für Flurförderzeuge.",
        ],
        "correct": [
            "c) Die Unfallverhütungsvorschriften (UVV);",
            "e) Die Betriebsanweisungen für Flurförderzeuge.",
        ],
    },
    {
        "question": "16. Um wie viel Prozent (%) darf die Tragfähigkeit eines Gabelstaplers bei der Aufnahme der Last überschritten werden?",
        "choices": [
            "a) 9,5 %;",
            "b) 15 %;",
            "c) 0 %;",
            "d) 20 %;",
            "e) 10 %.",
        ],
        "correct": ["c) 0 %;"],
    },
    {
        "question": "17. Wie verhalten Sie sich richtig, wenn das Transportgut beschädigt wurde?",
        "choices": [
            "a) Die Ladung so verstauen, dass von vorne nichts zu sehen ist;",
            "b) Karton wieder zukleben;",
            "c) Ich mache gar nichts, da die Versicherung den Schaden ersetzt;",
            "d) Meinem Vorgesetzten melden;",
            "e) Die unzerstörte Ware kann unter Kollegen verteilt werden.",
        ],
        "correct": ["d) Meinem Vorgesetzten melden;"],
    },
    {
        "question": "18. Wie ist die richtige Reihenfolge beim Stapeln?",
        "image": "v2_q18_reihenfolge.jpg",
        "choices": ["a) a)", "b) b)", "c) c)"],
        "correct": ["a) a)"],
    },
    {
        "question": "19. Dürfen bei einem Gabelstapler defekte Sicherungen überbrückt werden?",
        "choices": [
            "a) Ja, mit Aluminiumpapier, wenn eine technische Abnahme bei der Berufsgenossenschaft erfolgt;",
            "b) Ja;",
            "c) Ja, aber nur von einer Elektrikerwerkstatt;",
            "d) Ja, mit einem dünnen Draht;",
            "e) Nein.",
        ],
        "correct": ["e) Nein."],
    },
    {
        "question": "20. Welche Flüssigkeit wird in eine Batterie nachgefüllt (wenn möglich)?",
        "choices": [
            "a) Destilliertes Wasser;",
            "b) Abgekochtes Wasser;",
            "c) Batteriesäure;",
            "d) Verdünnte Schwefelsäure;",
            "e) Kalkfreies Leitungswasser.",
        ],
        "correct": ["a) Destilliertes Wasser;"],
    },
]

# Перемешивание вопросов при первой загрузке
if "quiz_data" not in st.session_state:
    shuffled_questions = QUESTIONS.copy()
    random.shuffle(shuffled_questions)
    st.session_state.quiz_data = shuffled_questions

if "current_index" not in st.session_state:
    st.session_state.current_index = 0
if "score" not in st.session_state:
    st.session_state.score = 0
if "submitted" not in st.session_state:
    st.session_state.submitted = False

st.title("🚜 Gabelstapler Prüfung - Variante 2")

total_q = len(st.session_state.quiz_data)
curr_i = st.session_state.current_index

if curr_i < total_q:
    q_data = st.session_state.quiz_data[curr_i]
    st.caption(f"Frage {curr_i + 1} von {total_q}")
    st.subheader(q_data["question"])

    if "image" in q_data:
        file_name = q_data["image"]
        img_path = BASE_DIR / file_name

        if img_path.is_file():
            st.image(str(img_path), use_container_width=True)
        else:
            st.error(
                f"⚠️ Изображение `{file_name}` не найдено в папке приложения ({BASE_DIR})."
            )

    is_multiselect = len(q_data["correct"]) > 1

    if is_multiselect:
        st.info("💡 Hinweis: Mehrere Antworten können richtig sein.")
        user_choices = []
        for choice in q_data["choices"]:
            if st.checkbox(choice, key=f"q_{curr_i}_{choice}"):
                user_choices.append(choice)
    else:
        user_selection = st.radio(
            "Wählen Sie eine Antwort:",
            q_data["choices"],
            index=None,
            key=f"q_{curr_i}_radio",
        )
        user_choices = [user_selection] if user_selection else []

    if not st.session_state.submitted:
        if st.button("Antworten", type="primary"):
            if not user_choices:
                st.warning("Bitte wählen Sie mindestens eine Antwort aus.")
            else:
                st.session_state.submitted = True
                if sorted(user_choices) == sorted(q_data["correct"]):
                    st.session_state.score += 1
                st.rerun()
    else:
        if sorted(user_choices) == sorted(q_data["correct"]):
            st.success("🟢 Richtig!")
        else:
            st.error("🔴 Falsch!")
            st.write("**Richtige Antwort(en):**")
            for ans in q_data["correct"]:
                st.write(f"- {ans}")

        if st.button("Nächste Frage ➡️"):
            st.session_state.current_index += 1
            st.session_state.submitted = False
            st.rerun()
else:
    st.balloons()
    st.success("🎉 Test abgeschlossen!")
    st.write(f"### Ihr Ergebnis: **{st.session_state.score} / {total_q}**")

    if st.button("Test neustarten"):
        shuffled_questions = QUESTIONS.copy()
        random.shuffle(shuffled_questions)
        st.session_state.quiz_data = shuffled_questions
        st.session_state.current_index = 0
        st.session_state.score = 0
        st.session_state.submitted = False
        st.rerun()
