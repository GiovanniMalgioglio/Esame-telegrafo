from collections.abc import Collection
from typing import Dict, List, Tuple, Set, Optional
from telegraph.elements import Message, Symbol, Station
from telegraph.exceptions import TelegraphException


class TelegraphManager:

    def __init__(self) -> None:
        self._stations = {}
        self._encoded_chs = {}
        self._connected = {}

    # R1
    def add_station(self, name: str) -> int:
        self._stations[name] = Station(name)
        self._connected[name] = set()
        return len(list(self._stations))

    @property
    def stations(self) -> Set[str]:
        return set(self._stations)

    def add_message(self, text: str, sender: str, receiver: str) -> Message:
        if sender not in self._stations or receiver not in self._stations:
            raise TelegraphException
        msg = Message(text, sender, receiver)
        self._stations[receiver].add_message(msg) 
        return msg

    # R2
    def get_destinations_by_frequency(self) -> Dict[int, List[str]]:
        freq_dest = {} #dict che associa il num di messaggi ricevuti alle stazioni che hanno ricevuto quel num di mess
        for station in self._stations.values():
            num_msg = station.get_num_messages()
            if num_msg not in freq_dest:
                freq_dest[num_msg] = [] #creo una lista vuota per quel numero (nella quale andranno le stazioni con quel numero)
            freq_dest[num_msg].append(station.name)
        
        for st_list in freq_dest.values():
            st_list.sort()

        return freq_dest

   
    def get_most_frequent_exchange(self) -> Tuple[str, str]:
        exchange_map = {}

        for station in self._stations.values(): #prendo tutte le stazioni
            for msg in station.messages:
                pair = tuple(sorted((msg.sender, msg.receiver)))  # coppia normalizzata, ignoro il verso
                if pair not in exchange_map:
                    exchange_map[pair] = 0
                exchange_map[pair] += 1

        # trovo la coppia con il valore massimo
        for pair in exchange_map:
            if exchange_map[pair] == max(exchange_map.values()):
                return pair

    # R3
    def add_character_encoding(self, character: str, symbol: Symbol, previous: Optional[str] = None) -> str:
        if previous is None:
            self._encoded_chs[character] = symbol
        else:
            if previous not in self._encoded_chs:
                raise TelegraphException
            self._encoded_chs[character] = self._encoded_chs[previous] + symbol
        return self._encoded_chs[character]

    def encode_text(self, text: str) -> List[str]:
        list_text = text.split()
        list_encoded = []
        for word in list_text:
            encoded_chs = [self._encoded_chs[ch] for ch in word]
            encoded_word = " ".join(encoded_chs)
            list_encoded.append(encoded_word)
        return list_encoded
        
    # R4
    def add_connection(self, station_1: str, station_2: str) -> None:
        self._connected[station_1].add(station_2)
        self._connected[station_2].add(station_1)

    def are_connected(self, station_1: str, station_2: str) -> bool:
        return station_2 in self._connected[station_1]

    def get_connected_stations(self, station: str) -> Set[str]:
        return self._connected[station]

    # R5
    def get_shortest_path(self, station_start: str, station_end: str) -> Optional[List[str]]:
        visited = set()                          # Inizializzo l’insieme dei nodi visitati
        if station_start == station_end:                         # Se il nodo iniziale è già quello finale...
            return 0                             # ...ritorno subito una lista con quel nodo

        paths = [[station_start]]                        # La coda(paths) contiene percorsi parziali, inizio con [start]
        visited.add(station_start)                       # Segno il nodo iniziale come visitato

        while paths:                             # Finché ho percorsi da esplorare nella coda...
            path = paths.pop(0)                  # Prendo il primo percorso inserito (FIFO)
            current = path[-1]                   # Prendo l'ultimo nodo del percorso (quello da espandere)

            for vicino in self._connected[current]:    # Esploro tutti i vicini del nodo corrente
                if vicino not in visited:        # Se il vicino non è stato ancora visitato...
                    new_path = path + [vicino]   # Creo un nuovo percorso aggiungendo il vicino
                    if vicino == station_end:            # Se il vicino è il nodo di destinazione...
                        return new_path         # ...ritorno subito questo nuovo percorso
                    visited.add(vicino)          # Segno il vicino come visitato
                    paths.append(new_path)       # Aggiungo il nuovo percorso alla coda per esplorarlo in futuro

        return None                                # Se esco dal while e non ho trovato nulla → ritorno lista vuota




