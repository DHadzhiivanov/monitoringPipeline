import pickle
import platform
import socket
import ssl
import subprocess
from curses import window
from datetime import datetime


class Server:
    def __init__(self, name, port, connection, priority):
        self.name = name
        self.port = port
        self.connection = connection.lower()
        self.priority = priority.lower()

        self.history = []
        self.alert = False

    def checkConnection(self):
        msg = ""
        success = False
        now = datetime.now()

        try:
            if self.connection == "plain":
                socket.create_connection((self.name, self.port), timeout=10)
                msg = f"{self.name} is up. On port {self.port} with {self.connection}"
                success = True
                self.alert = False

            elif self.connection == "ssl":
                context = ssl.create_default_context()
                conn = context.wrap_socket(
                    socket.create_connection((self.name, self.port), timeout=10),
                    server_hostname=self.name,
                )
                conn.close()
                msg = f"{self.name} is up. On port {self.port} with {self.connection}"
                success = True
                self.alert = False
            else:
                if self.ping():
                    msg = (
                        f"{self.name} is up. On port {self.port} with {self.connection}"
                    )
                    success = True
                    self.alert = False

        except socket.timeout:
            msg = f"{self.name} timeout. On port {self.port}"
            success = False
            self.alert = False
        except (ConnectionRefusedError, ConnectionResetError) as e:
            msg = f"server: {self.name} {e}"
            success = False
            self.alert = True
        except Exception as e:
            msg = f"No clue?: {e}"
            success = False
            self.alert = True

        self.createHistory(msg, success, now)

    def createHistory(self, msg, success, now):
        historyMax = 100
        self.history.append((msg, success, now))

        while len(self.history) > historyMax:
            self.history.pop(0)

        self.history.append((now, success, msg))
        return success

    def ping(self):
        try:
            output = subprocess.check_output(
                "ping -{} 1 {}".format(
                    "n" if platform.system().lower() == "windows" else "c", self.name
                ),
                shell=True,
                universal_newlines=True,
            )
            if "unreachable" in output:
                return False
            else:
                return True
        except Exception:
            return False


if __name__ == "__main__":
    try:
        servers = pickle.load(open("servers.pickle", "rb"))
    except:
        servers = [
            Server("reddit.com", 80, "plain", "high"),
            Server("google.com", 80, "plain", "high"),
            Server("msn.com", 80, "plain", "high"),
            Server("localhost", 80, "ping", "high"),
        ]

    for server in servers:
        server.checkConnection()
        print(len(server.history))

    pickle.dump(servers, open("servers.pickle", "wb"))
