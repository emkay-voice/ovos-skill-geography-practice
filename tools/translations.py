# Copyright 2026 emkay-voice
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""The skill's texts in Emkay's further languages - Italian, Dutch,
Portuguese (Brazil and Portugal), Catalan, Galician, Basque, Swedish and
Norwegian Bokmål - written
into locale/ next to the five the skill was made with.

    python tools/translations.py [path to ovos-skill-geography]

about_country*.dialog is ovos-skill-geography's own wording, copied from
its locale/. Machine-assisted translations: corrections are welcome, here or
through OVOS Translate.
"""
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOCALE = ROOT / "locale"
SHARED = ["about_country.dialog", "about_country_no_borders.dialog"]

T = {}
T["it-IT"] = {
    "continue_teaching_prompt.dialog": ["di' ripeti per sentirlo di nuovo, o di' qualsiasi altra cosa per continuare"],
    "needs_screen.dialog": ["quel quiz ha bisogno di uno schermo per mostrare la mappa e le bandiere, e qui non ce l'ho. Prova invece il quiz sulle capitali."],
    "nothing_taught_yet.dialog": ["non ti ho ancora insegnato niente in questa sessione - prova prima insegnami l'Europa"],
    "no.voc": ["no", "sbagliato", "non confina", "falso"],
    "quiz_borders.intent": ["fammi un quiz sui confini", "interrogami sui confini dei paesi"],
    "quiz_capitals.intent": ["fammi un quiz sulle capitali", "interrogami sulle capitali"],
    "quiz_continents.intent": ["fammi un quiz sui continenti", "interrogami sui continenti"],
    "quiz_correct.dialog": ["esatto", "giusto"],
    "quiz_finished.dialog": ["ne hai indovinate {correct} su {total}"],
    "quiz_flags.intent": ["fammi un quiz sulle bandiere", "quiz delle bandiere", "mostrami delle bandiere e fammi indovinare"],
    "quiz_incorrect_border_no.dialog": ["non proprio, {country} non confina con {other}"],
    "quiz_incorrect_border_yes.dialog": ["non proprio, {country} confina con {other}"],
    "quiz_incorrect_capital.dialog": ["non proprio, la capitale di {country} è {capital}"],
    "quiz_incorrect_continent.dialog": ["non proprio, {country} si trova in {continent}"],
    "quiz_incorrect_country.dialog": ["non proprio, quello è {country}", "no, quello è {country}"],
    "quiz_map.intent": ["fammi un quiz sulla mappa", "mostrami dei paesi sulla mappa e fammi indovinare", "quiz della mappa"],
    "quiz_no_answer.dialog": ["non ho sentito una risposta"],
    "quiz_question_border.dialog": ["{country} confina con {other}?"],
    "quiz_question_capital.dialog": ["qual è la capitale di {country}?"],
    "quiz_question_continent.dialog": ["in quale continente si trova {country}?"],
    "quiz_question_flag.dialog": ["di chi è questa bandiera?", "quale paese ha questa bandiera?"],
    "quiz_question_map.dialog": ["che paese è questo?", "come si chiama il paese in blu?"],
    "quiz_taught.intent": ["interrogami su quello che mi hai insegnato", "fammi un quiz su quello che ho appena imparato"],
    "region_not_understood.dialog": ["non conosco una regione chiamata {region}"],
    "repeat.voc": ["ripeti", "ancora", "dillo di nuovo", "un'altra volta"],
    "teaching_finished.dialog": ["sono {count} paesi - di' interrogami su quello che mi hai insegnato per esercitarti"],
    "teach_me.intent": ["insegnami {region}", "insegnami la geografia di {region}", "parlami dei paesi di {region}"],
    "yes.voc": ["sì", "si", "esatto", "giusto", "confina", "vero"],
    "_skill": {"name": "Esercizi di geografia",
               "description": "Esercizi di geografia - quiz e lezioni su capitali, continenti e confini dei 194 stati membri dell'ONU, con mappe e bandiere sullo schermo. Completamente offline.",
               "examples": ["fammi un quiz sulle capitali", "fammi un quiz sui continenti", "fammi un quiz sulla mappa",
                            "fammi un quiz sulle bandiere", "insegnami l'Europa"]},
}
T["nl-NL"] = {
    "continue_teaching_prompt.dialog": ["zeg herhaal om het nog eens te horen, of zeg iets anders om verder te gaan"],
    "needs_screen.dialog": ["voor die quiz heb ik een scherm nodig voor de kaart en de vlaggen, en dat heb ik hier niet. Probeer de quiz over hoofdsteden."],
    "nothing_taught_yet.dialog": ["ik heb je deze keer nog niets geleerd - probeer eerst leer me over Europa"],
    "no.voc": ["nee", "fout", "niet waar", "grenst niet"],
    "quiz_borders.intent": ["overhoor me over grenzen", "quiz me over landsgrenzen"],
    "quiz_capitals.intent": ["overhoor me over hoofdsteden", "quiz me over hoofdsteden"],
    "quiz_continents.intent": ["overhoor me over werelddelen", "quiz me over continenten"],
    "quiz_correct.dialog": ["goed zo", "dat klopt"],
    "quiz_finished.dialog": ["je had er {correct} van de {total} goed"],
    "quiz_flags.intent": ["quiz me over vlaggen", "vlaggenquiz", "laat me vlaggen zien en laat me raden"],
    "quiz_incorrect_border_no.dialog": ["niet helemaal, {country} grenst niet aan {other}"],
    "quiz_incorrect_border_yes.dialog": ["niet helemaal, {country} grenst wel aan {other}"],
    "quiz_incorrect_capital.dialog": ["niet helemaal, de hoofdstad van {country} is {capital}"],
    "quiz_incorrect_continent.dialog": ["niet helemaal, {country} ligt in {continent}"],
    "quiz_incorrect_country.dialog": ["niet helemaal, dat is {country}", "nee, dat is {country}"],
    "quiz_map.intent": ["quiz me over de kaart", "laat me landen op de kaart zien en laat me raden", "kaartquiz"],
    "quiz_no_answer.dialog": ["ik hoorde geen antwoord"],
    "quiz_question_border.dialog": ["grenst {country} aan {other}?"],
    "quiz_question_capital.dialog": ["wat is de hoofdstad van {country}?"],
    "quiz_question_continent.dialog": ["in welk werelddeel ligt {country}?"],
    "quiz_question_flag.dialog": ["van wie is deze vlag?", "welk land heeft deze vlag?"],
    "quiz_question_map.dialog": ["welk land is dit?", "hoe heet het blauwe land?"],
    "quiz_taught.intent": ["overhoor me over wat je me geleerd hebt", "quiz me over wat ik net geleerd heb"],
    "region_not_understood.dialog": ["ik ken geen gebied dat {region} heet"],
    "repeat.voc": ["herhaal", "nog eens", "zeg dat nog eens", "nog een keer"],
    "teaching_finished.dialog": ["dat waren {count} landen - zeg overhoor me over wat je me geleerd hebt om te oefenen"],
    "teach_me.intent": ["leer me over {region}", "leer me de aardrijkskunde van {region}"],
    "yes.voc": ["ja", "klopt", "juist", "grenst wel", "dat klopt"],
    "_skill": {"name": "Aardrijkskunde oefenen",
               "description": "Aardrijkskunde oefenen - quizzen en lessen over hoofdsteden, werelddelen en grenzen van de 194 lidstaten van de VN, met kaarten en vlaggen op het scherm. Volledig offline.",
               "examples": ["overhoor me over hoofdsteden", "overhoor me over werelddelen", "quiz me over de kaart",
                            "quiz me over vlaggen", "leer me over Europa"]},
}
_PT = {
    "continue_teaching_prompt.dialog": ["diz repetir para ouvir outra vez, ou diz outra coisa qualquer para continuar"],
    "needs_screen.dialog": ["esse quiz precisa de um ecrã para mostrar o mapa e as bandeiras, e aqui não tenho nenhum. Experimenta antes o quiz de capitais."],
    "nothing_taught_yet.dialog": ["ainda não te ensinei nada nesta sessão - experimenta primeiro ensina-me sobre a Europa"],
    "no.voc": ["não", "errado", "não faz fronteira", "falso"],
    "quiz_borders.intent": ["faz-me um quiz de fronteiras", "pergunta-me sobre fronteiras entre países"],
    "quiz_capitals.intent": ["faz-me um quiz de capitais", "pergunta-me sobre capitais"],
    "quiz_continents.intent": ["faz-me um quiz de continentes", "pergunta-me sobre continentes"],
    "quiz_correct.dialog": ["certo", "está certo"],
    "quiz_finished.dialog": ["acertaste {correct} de {total}"],
    "quiz_flags.intent": ["faz-me um quiz de bandeiras", "quiz de bandeiras", "mostra-me bandeiras e deixa-me adivinhar"],
    "quiz_incorrect_border_no.dialog": ["não exatamente, {country} não faz fronteira com {other}"],
    "quiz_incorrect_border_yes.dialog": ["não exatamente, {country} faz fronteira com {other}"],
    "quiz_incorrect_capital.dialog": ["não exatamente, a capital de {country} é {capital}"],
    "quiz_incorrect_continent.dialog": ["não exatamente, {country} fica em {continent}"],
    "quiz_incorrect_country.dialog": ["não exatamente, esse é {country}", "não, esse é {country}"],
    "quiz_map.intent": ["faz-me um quiz do mapa", "mostra-me países no mapa e deixa-me adivinhar", "quiz do mapa"],
    "quiz_no_answer.dialog": ["não ouvi nenhuma resposta"],
    "quiz_question_border.dialog": ["{country} faz fronteira com {other}?"],
    "quiz_question_capital.dialog": ["qual é a capital de {country}?"],
    "quiz_question_continent.dialog": ["em que continente fica {country}?"],
    "quiz_question_flag.dialog": ["de quem é esta bandeira?", "que país tem esta bandeira?"],
    "quiz_question_map.dialog": ["que país é este?", "como se chama o país a azul?"],
    "quiz_taught.intent": ["pergunta-me sobre o que me ensinaste", "faz-me um quiz sobre o que acabei de aprender"],
    "region_not_understood.dialog": ["não conheço nenhuma região chamada {region}"],
    "repeat.voc": ["repetir", "repete", "outra vez", "mais uma vez"],
    "teaching_finished.dialog": ["foram {count} países - diz pergunta-me sobre o que me ensinaste para praticar"],
    "teach_me.intent": ["ensina-me sobre {region}", "ensina-me a geografia de {region}"],
    "yes.voc": ["sim", "certo", "correto", "faz fronteira", "verdade"],
}
T["pt-PT"] = dict(_PT, _skill={
    "name": "Prática de geografia",
    "description": "Prática de geografia - quizzes e lições sobre capitais, continentes e fronteiras dos 194 estados membros da ONU, com mapas e bandeiras no ecrã. Totalmente offline.",
    "examples": ["faz-me um quiz de capitais", "faz-me um quiz de continentes", "faz-me um quiz do mapa",
                 "faz-me um quiz de bandeiras", "ensina-me sobre a Europa"]})
T["pt-BR"] = dict(_PT, **{
    "continue_teaching_prompt.dialog": ["diga repetir para ouvir de novo, ou diga qualquer outra coisa para continuar"],
    "needs_screen.dialog": ["esse quiz precisa de uma tela para mostrar o mapa e as bandeiras, e aqui não tenho nenhuma. Tente o quiz de capitais."],
    "nothing_taught_yet.dialog": ["ainda não te ensinei nada nesta sessão - tente primeiro me ensine sobre a Europa"],
    "quiz_borders.intent": ["me faça um quiz de fronteiras", "me pergunte sobre fronteiras entre países"],
    "quiz_capitals.intent": ["me faça um quiz de capitais", "me pergunte sobre capitais"],
    "quiz_continents.intent": ["me faça um quiz de continentes", "me pergunte sobre continentes"],
    "quiz_finished.dialog": ["você acertou {correct} de {total}"],
    "quiz_flags.intent": ["me faça um quiz de bandeiras", "quiz de bandeiras", "me mostre bandeiras e me deixe adivinhar"],
    "quiz_map.intent": ["me faça um quiz do mapa", "me mostre países no mapa e me deixe adivinhar", "quiz do mapa"],
    "quiz_question_map.dialog": ["que país é este?", "como se chama o país em azul?"],
    "quiz_taught.intent": ["me pergunte sobre o que você me ensinou", "me faça um quiz sobre o que acabei de aprender"],
    "repeat.voc": ["repetir", "repete", "de novo", "mais uma vez"],
    "teaching_finished.dialog": ["foram {count} países - diga me pergunte sobre o que você me ensinou para praticar"],
    "teach_me.intent": ["me ensine sobre {region}", "me ensine a geografia de {region}"],
    "_skill": {"name": "Prática de geografia",
               "description": "Prática de geografia - quizzes e lições sobre capitais, continentes e fronteiras dos 194 estados membros da ONU, com mapas e bandeiras na tela. Totalmente offline.",
               "examples": ["me faça um quiz de capitais", "me faça um quiz de continentes", "me faça um quiz do mapa",
                            "me faça um quiz de bandeiras", "me ensine sobre a Europa"]}})
T["ca-ES"] = {
    "continue_teaching_prompt.dialog": ["digues repeteix per sentir-ho una altra vegada, o digues qualsevol altra cosa per continuar"],
    "needs_screen.dialog": ["aquest qüestionari necessita una pantalla per mostrar el mapa i les banderes, i aquí no en tinc. Prova millor el qüestionari de capitals."],
    "nothing_taught_yet.dialog": ["encara no t'he ensenyat res en aquesta sessió - prova primer ensenya'm Europa"],
    "no.voc": ["no", "incorrecte", "no hi fa frontera", "fals"],
    "quiz_borders.intent": ["fes-me un qüestionari de fronteres", "pregunta'm sobre les fronteres dels països"],
    "quiz_capitals.intent": ["fes-me un qüestionari de capitals", "pregunta'm sobre capitals"],
    "quiz_continents.intent": ["fes-me un qüestionari de continents", "pregunta'm sobre continents"],
    "quiz_correct.dialog": ["correcte", "molt bé"],
    "quiz_finished.dialog": ["n'has encertat {correct} de {total}"],
    "quiz_flags.intent": ["fes-me un qüestionari de banderes", "qüestionari de banderes", "ensenya'm banderes i deixa'm endevinar"],
    "quiz_incorrect_border_no.dialog": ["no ben bé, {country} no fa frontera amb {other}"],
    "quiz_incorrect_border_yes.dialog": ["no ben bé, {country} sí que fa frontera amb {other}"],
    "quiz_incorrect_capital.dialog": ["no ben bé, la capital de {country} és {capital}"],
    "quiz_incorrect_continent.dialog": ["no ben bé, {country} és a {continent}"],
    "quiz_incorrect_country.dialog": ["no ben bé, aquest és {country}", "no, aquest és {country}"],
    "quiz_map.intent": ["fes-me un qüestionari del mapa", "ensenya'm països al mapa i deixa'm endevinar", "qüestionari del mapa"],
    "quiz_no_answer.dialog": ["no he sentit cap resposta"],
    "quiz_question_border.dialog": ["{country} fa frontera amb {other}?"],
    "quiz_question_capital.dialog": ["quina és la capital de {country}?"],
    "quiz_question_continent.dialog": ["a quin continent és {country}?"],
    "quiz_question_flag.dialog": ["de qui és aquesta bandera?", "quin país té aquesta bandera?"],
    "quiz_question_map.dialog": ["quin país és aquest?", "com es diu el país en blau?"],
    "quiz_taught.intent": ["pregunta'm sobre el que m'has ensenyat", "fes-me un qüestionari del que acabo d'aprendre"],
    "region_not_understood.dialog": ["no conec cap regió que es digui {region}"],
    "repeat.voc": ["repeteix", "una altra vegada", "torna-ho a dir"],
    "teaching_finished.dialog": ["han estat {count} països - digues pregunta'm sobre el que m'has ensenyat per practicar"],
    "teach_me.intent": ["ensenya'm {region}", "ensenya'm la geografia de {region}"],
    "yes.voc": ["sí", "correcte", "és cert", "hi fa frontera"],
    "_skill": {"name": "Pràctica de geografia",
               "description": "Pràctica de geografia - qüestionaris i lliçons sobre capitals, continents i fronteres dels 194 estats membres de l'ONU, amb mapes i banderes a la pantalla. Totalment fora de línia.",
               "examples": ["fes-me un qüestionari de capitals", "fes-me un qüestionari de continents",
                            "fes-me un qüestionari del mapa", "fes-me un qüestionari de banderes", "ensenya'm Europa"]},
}
T["gl-ES"] = {
    "continue_teaching_prompt.dialog": ["di repite para escoitalo outra vez, ou di calquera outra cousa para continuar"],
    "needs_screen.dialog": ["ese cuestionario precisa unha pantalla para amosar o mapa e as bandeiras, e aquí non teño ningunha. Proba mellor o cuestionario de capitais."],
    "nothing_taught_yet.dialog": ["aínda non che ensinei nada nesta sesión - proba primeiro ensíname Europa"],
    "no.voc": ["non", "incorrecto", "non fai fronteira", "falso"],
    "quiz_borders.intent": ["faime un cuestionario de fronteiras", "pregúntame sobre as fronteiras dos países"],
    "quiz_capitals.intent": ["faime un cuestionario de capitais", "pregúntame sobre capitais"],
    "quiz_continents.intent": ["faime un cuestionario de continentes", "pregúntame sobre continentes"],
    "quiz_correct.dialog": ["correcto", "moi ben"],
    "quiz_finished.dialog": ["acertaches {correct} de {total}"],
    "quiz_flags.intent": ["faime un cuestionario de bandeiras", "cuestionario de bandeiras", "amósame bandeiras e déixame adiviñar"],
    "quiz_incorrect_border_no.dialog": ["non exactamente, {country} non fai fronteira con {other}"],
    "quiz_incorrect_border_yes.dialog": ["non exactamente, {country} si fai fronteira con {other}"],
    "quiz_incorrect_capital.dialog": ["non exactamente, a capital de {country} é {capital}"],
    "quiz_incorrect_continent.dialog": ["non exactamente, {country} está en {continent}"],
    "quiz_incorrect_country.dialog": ["non exactamente, ese é {country}", "non, ese é {country}"],
    "quiz_map.intent": ["faime un cuestionario do mapa", "amósame países no mapa e déixame adiviñar", "cuestionario do mapa"],
    "quiz_no_answer.dialog": ["non escoitei ningunha resposta"],
    "quiz_question_border.dialog": ["{country} fai fronteira con {other}?"],
    "quiz_question_capital.dialog": ["cal é a capital de {country}?"],
    "quiz_question_continent.dialog": ["en que continente está {country}?"],
    "quiz_question_flag.dialog": ["de quen é esta bandeira?", "que país ten esta bandeira?"],
    "quiz_question_map.dialog": ["que país é este?", "como se chama o país en azul?"],
    "quiz_taught.intent": ["pregúntame sobre o que me ensinaches", "faime un cuestionario do que acabo de aprender"],
    "region_not_understood.dialog": ["non coñezo ningunha rexión chamada {region}"],
    "repeat.voc": ["repite", "outra vez", "dío outra vez"],
    "teaching_finished.dialog": ["foron {count} países - di pregúntame sobre o que me ensinaches para practicar"],
    "teach_me.intent": ["ensíname {region}", "ensíname a xeografía de {region}"],
    "yes.voc": ["si", "correcto", "é certo", "fai fronteira"],
    "_skill": {"name": "Práctica de xeografía",
               "description": "Práctica de xeografía - cuestionarios e leccións sobre capitais, continentes e fronteiras dos 194 estados membros da ONU, con mapas e bandeiras na pantalla. Totalmente sen conexión.",
               "examples": ["faime un cuestionario de capitais", "faime un cuestionario de continentes",
                            "faime un cuestionario do mapa", "faime un cuestionario de bandeiras", "ensíname Europa"]},
}
T["eu-ES"] = {
    "continue_teaching_prompt.dialog": ["esan errepikatu berriro entzuteko, edo esan beste edozer jarraitzeko"],
    "needs_screen.dialog": ["galdetegi horrek pantaila bat behar du mapa eta banderak erakusteko, eta hemen ez daukat. Saiatu hiriburuen galdetegiarekin."],
    "nothing_taught_yet.dialog": ["oraindik ez dizut ezer irakatsi saio honetan - saiatu lehenik irakatsi Europa"],
    "no.voc": ["ez", "okerra", "ez du mugarik", "gezurra"],
    "quiz_borders.intent": ["egin mugen galdetegi bat", "galdetu herrialdeen mugei buruz"],
    "quiz_capitals.intent": ["egin hiriburuen galdetegi bat", "galdetu hiriburuei buruz"],
    "quiz_continents.intent": ["egin kontinenteen galdetegi bat", "galdetu kontinenteei buruz"],
    "quiz_correct.dialog": ["zuzena", "ondo"],
    "quiz_finished.dialog": ["{total} galderatatik {correct} asmatu dituzu"],
    "quiz_flags.intent": ["egin banderen galdetegi bat", "banderen galdetegia", "erakutsi banderak eta utzi asmatzen"],
    "quiz_incorrect_border_no.dialog": ["ez guztiz, {country} eta {other} ez dira mugakideak"],
    "quiz_incorrect_border_yes.dialog": ["ez guztiz, {country} eta {other} mugakideak dira"],
    "quiz_incorrect_capital.dialog": ["ez guztiz, {country}: hiriburua {capital} da"],
    "quiz_incorrect_continent.dialog": ["ez guztiz, {country}: {continent} kontinentean dago"],
    "quiz_incorrect_country.dialog": ["ez guztiz, hori {country} da", "ez, hori {country} da"],
    "quiz_map.intent": ["egin maparen galdetegi bat", "erakutsi herrialdeak mapan eta utzi asmatzen", "maparen galdetegia"],
    "quiz_no_answer.dialog": ["ez dut erantzunik entzun"],
    "quiz_question_border.dialog": ["{country} eta {other} mugakideak dira?"],
    "quiz_question_capital.dialog": ["{country}: zein da hiriburua?"],
    "quiz_question_continent.dialog": ["{country}: zein kontinentetan dago?"],
    "quiz_question_flag.dialog": ["norena da bandera hau?", "zein herrialdek du bandera hau?"],
    "quiz_question_map.dialog": ["zein herrialde da hau?", "nola du izena herrialde urdinak?"],
    "quiz_taught.intent": ["galdetu irakatsi didazunari buruz", "egin galdetegi bat ikasi berri dudanari buruz"],
    "region_not_understood.dialog": ["ez dut ezagutzen izen hau duen eskualderik: {region}"],
    "repeat.voc": ["errepikatu", "berriro", "esan berriro"],
    "teaching_finished.dialog": ["{count} herrialde izan dira - esan galdetu irakatsi didazunari buruz praktikatzeko"],
    "teach_me.intent": ["irakatsi {region}", "irakatsi {region} geografia"],
    "yes.voc": ["bai", "zuzena", "egia", "mugakideak dira"],
    "_skill": {"name": "Geografia praktikatu",
               "description": "Geografia praktikatu - NBEko 194 estatu kideen hiriburu, kontinente eta mugen galdetegiak eta ikasgaiak, mapak eta banderak pantailan. Konexiorik gabe.",
               "examples": ["egin hiriburuen galdetegi bat", "egin kontinenteen galdetegi bat",
                            "egin maparen galdetegi bat", "egin banderen galdetegi bat", "irakatsi Europa"]},
}


T["sv-SE"] = {
    "continue_teaching_prompt.dialog": ["säg upprepa för att höra den igen, eller säg något annat för att fortsätta"],
    "needs_screen.dialog": ["den frågesporten behöver en skärm att visa kartan och flaggorna på, och här har jag ingen. Prova frågesporten om huvudstäder i stället."],
    "nothing_taught_yet.dialog": ["jag har inte lärt dig något än den här gången - prova lär mig om Europa först"],
    "no.voc": ["nej", "fel", "det gör det inte", "det gör den inte"],
    "quiz_borders.intent": ["förhör mig på landgränser", "testa mig på landgränser", "förhör mig på gränser"],
    "quiz_capitals.intent": ["förhör mig på huvudstäder", "testa mig på huvudstäder"],
    "quiz_continents.intent": ["förhör mig på kontinenter", "förhör mig på världsdelar", "testa mig på kontinenter"],
    "quiz_correct.dialog": ["rätt", "det stämmer"],
    "quiz_finished.dialog": ["du hade {correct} av {total} rätt"],
    "quiz_flags.intent": ["förhör mig på flaggor", "testa mig på flaggor", "flaggquiz", "visa mig flaggor och låt mig gissa"],
    "quiz_incorrect_border_no.dialog": ["fel, {country} gränsar inte till {other}"],
    "quiz_incorrect_border_yes.dialog": ["fel, {country} gränsar till {other}"],
    "quiz_incorrect_capital.dialog": ["fel, huvudstaden i {country} är {capital}"],
    "quiz_incorrect_continent.dialog": ["fel, {country} ligger i {continent}"],
    "quiz_incorrect_country.dialog": ["inte riktigt, det är {country}", "nej, det här är {country}"],
    "quiz_map.intent": ["förhör mig på kartan", "förhör mig på länder på kartan", "visa mig länder på kartan och låt mig gissa", "kartquiz"],
    "quiz_no_answer.dialog": ["jag hörde inget svar"],
    "quiz_question_border.dialog": ["gränsar {country} till {other}"],
    "quiz_question_capital.dialog": ["vad är huvudstaden i {country}"],
    "quiz_question_continent.dialog": ["vilken kontinent ligger {country} i"],
    "quiz_question_flag.dialog": ["vems flagga är det här?", "vilket land har den här flaggan?"],
    "quiz_question_map.dialog": ["vilket land är det här?", "vad heter det blå landet?"],
    "quiz_taught.intent": ["förhör mig på det du lärde mig", "förhör mig på det jag just lärde mig"],
    "region_not_understood.dialog": ["jag känner inte till någon region som heter {region}"],
    "repeat.voc": ["upprepa", "igen", "säg det igen", "en gång till"],
    "teaching_finished.dialog": ["det var {count} länder - säg förhör mig på det du lärde mig för att öva på dem"],
    "teach_me.intent": ["lär mig om {region}", "lär mig geografi för {region}"],
    "yes.voc": ["ja", "japp", "rätt", "korrekt", "det gör det", "det gör den"],
    "_skill": {"name": "Geografiövning",
               "description": "Geografiövning - frågesporter och lektioner om huvudstäder, kontinenter och landgränser för FN:s 194 medlemsländer, med kartor och flaggor på skärmen. Helt offline.",
               "examples": ["förhör mig på huvudstäder", "förhör mig på kontinenter", "förhör mig på kartan",
                            "förhör mig på flaggor", "lär mig om Europa"]},
}

T["nb-NO"] = {
    "continue_teaching_prompt.dialog": ["si gjenta for å høre den igjen, eller si noe annet for å fortsette"],
    "needs_screen.dialog": ["den quizen trenger en skjerm å vise kartet og flaggene på, og her har jeg ingen. Prøv quizen om hovedsteder i stedet."],
    "nothing_taught_yet.dialog": ["jeg har ikke lært deg noe ennå denne gangen - prøv lær meg om Europa først"],
    "no.voc": ["nei", "feil", "det gjør det ikke", "det gjør den ikke"],
    "quiz_borders.intent": ["quiz meg i landegrenser", "test meg i landegrenser", "quiz meg i grenser"],
    "quiz_capitals.intent": ["quiz meg i hovedsteder", "test meg i hovedsteder"],
    "quiz_continents.intent": ["quiz meg i kontinenter", "quiz meg i verdensdeler", "test meg i kontinenter"],
    "quiz_correct.dialog": ["riktig", "det stemmer"],
    "quiz_finished.dialog": ["du fikk {correct} av {total} riktige"],
    "quiz_flags.intent": ["quiz meg i flagg", "test meg i flagg", "flaggquiz", "vis meg flagg og la meg gjette"],
    "quiz_incorrect_border_no.dialog": ["feil, {country} grenser ikke til {other}"],
    "quiz_incorrect_border_yes.dialog": ["feil, {country} grenser til {other}"],
    "quiz_incorrect_capital.dialog": ["feil, hovedstaden i {country} er {capital}"],
    "quiz_incorrect_continent.dialog": ["feil, {country} ligger i {continent}"],
    "quiz_incorrect_country.dialog": ["ikke helt, det er {country}", "nei, dette er {country}"],
    "quiz_map.intent": ["quiz meg i kartet", "quiz meg i land på kartet", "vis meg land på kartet og la meg gjette", "kartquiz"],
    "quiz_no_answer.dialog": ["jeg hørte ikke noe svar"],
    "quiz_question_border.dialog": ["grenser {country} til {other}"],
    "quiz_question_capital.dialog": ["hva er hovedstaden i {country}"],
    "quiz_question_continent.dialog": ["hvilket kontinent ligger {country} i"],
    "quiz_question_flag.dialog": ["hvem sitt flagg er dette?", "hvilket land har dette flagget?"],
    "quiz_question_map.dialog": ["hvilket land er dette?", "hva heter det blå landet?"],
    "quiz_taught.intent": ["quiz meg i det du lærte meg", "quiz meg i det jeg nettopp lærte"],
    "region_not_understood.dialog": ["jeg kjenner ikke en region som heter {region}"],
    "repeat.voc": ["gjenta", "igjen", "si det igjen", "en gang til"],
    "teaching_finished.dialog": ["det var {count} land - si quiz meg i det du lærte meg for å øve på dem"],
    "teach_me.intent": ["lær meg om {region}", "lær meg geografi for {region}"],
    "yes.voc": ["ja", "jepp", "riktig", "korrekt", "det gjør det", "det gjør den"],
    "_skill": {"name": "Geografiøving",
               "description": "Geografiøving - quizer og undervisning i hovedsteder, kontinenter og landegrenser for FNs 194 medlemsland, med kart og flagg på skjermen. Helt offline.",
               "examples": ["quiz meg i hovedsteder", "quiz meg i kontinenter", "quiz meg i kartet",
                            "quiz meg i flagg", "lær meg om Europa"]},
}


def main():
    geography = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT.parent / "ovos-skill-geography"
    en = json.loads((LOCALE / "en-US" / "skill.json").read_text(encoding="utf-8"))
    for lang, files in T.items():
        folder = LOCALE / lang
        folder.mkdir(exist_ok=True)
        for name, lines in files.items():
            if not name.startswith("_"):
                (folder / name).write_text("\n".join(lines) + "\n", encoding="utf-8")
        for name in SHARED:
            shutil.copy(geography / "locale" / lang / name, folder / name)
        meta = dict(en)
        meta.update(files["_skill"])
        (folder / "skill.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(lang, "done")


if __name__ == "__main__":
    main()
