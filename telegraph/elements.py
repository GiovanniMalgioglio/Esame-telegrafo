class Symbol:
    DOT = "."
    DASH = "-"


class Message:
    def __init__(self, text, sender, receiver):
        self._text = text
        self._sender = sender
        self._receiver = receiver

    @property
    def text(self) -> str:
        return self._text

    @property
    def sender(self) -> str:
        return self._sender

    @property
    def receiver(self) -> str:
        return self._receiver
    
    def __len__(self) -> int:
        lunghezza = []
        for lettera in self._text:
            lunghezza.append(lettera)
        return len(lunghezza)

    def add_station(self, sender, receiver):
        pass

    @property
    def stations(self):
        pass

class Station:
    def __init__(self,name):
        self._name = name
        self._messages = []
    
    @property
    def name(self):
        return self._name

    def add_messages(self,message):
        self._messages.append(message)
    
    def get_num_messages(self):
        return len(self._messages)
    
    @property
    def messages(self):
        return self._messages
        