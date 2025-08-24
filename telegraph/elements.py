class Symbol:
    DOT = "."
    DASH = "-"


class Message:
    def __init__(self, text, sender, receiver):
        self._text = text
        self._sender = sender
        self._receiver= receiver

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
        lenght = 0
        for ch in self._text:
            lenght +=1 
        return lenght

    def add_station(self, sender, receiver):
        pass

    @property
    def stations(self):
        pass

class Station:
    def __init__(self, name):
        self._name = name
        self._messages = [] #received

    @property
    def name(self):
        return self._name

    def add_message(self, message: "Message"): #received
        self.messages.append(message)

    def get_num_messages(self):
        return len(self._messages)

    @property
    def messages(self):
        return self._messages
