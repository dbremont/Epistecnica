---
tags: [note, computer-network, protocol]
---

# Server Send Events (SSE)


Server-sent events (SSE) is a protocol for sending real-time updates or events from a server to a client over a single HTTP connection. It is often used to push real-time data, notifications, or updates from the server to web browsers and applications. SSE is based on a simple and efficient protocol that consists of plain text messages sent from the server to the client.

Here’s an overview of the Server-Sent Events protocol:

1. **Connection Initialization:**
    - The client initiates an SSE connection by creating an `EventSource` object in JavaScript. The client specifies the URL of the SSE endpoint it wants to connect to.
    
    ```jsx
    const eventSource = new EventSource('/sse-endpoint');
    ```
    
    - The client sends an HTTP GET request to the specified SSE endpoint on the server. The server acknowledges this request and begins preparing to send events.
2. **Server-to-Client Event Messages:**
    - Once the SSE connection is established, the server can send event messages to the client.
    - Each event message consists of a plain text string with the following structure:
    
    ```
    event: <event-name>
    data: <event-data>
    ```
    
    - The `event` field is optional and specifies the type or name of the event. It allows clients to differentiate between different types of events if needed.
    - The `data` field contains the payload or data associated with the event.
    
    Example SSE event message:
    
    ```
    event: update
    data: {"message": "A new update is available."}
    ```
    
    - Event messages are separated by a double newline (`\n\n`) to indicate the end of one event and the start of the next.
3. **Client-Side Event Handling:**
    - On the client side, JavaScript code can listen for incoming events and handle them using event listeners.
    - The `event` field in the event message defines event listeners. If the `event` field is omitted, the event is treated as a generic event.
    
    ```jsx
    eventSource.addEventListener('update', (event) => {    const eventData = JSON.parse(event.data);    // Handle the 'update' event});
    ```
    
4. **Connection Keep-Alive:**
    - SSE connections are designed to be long-lived and are kept open by the server. The server periodically sends a heartbeat or comment line to keep the connection alive.
    
    ```
    :keep-alive
    ```
    
    - The `:keep-alive` comment line ensures that the connection remains open even if there is no data to send.
5. **Error Handling:**
    - SSE connections can handle errors and connection interruptions gracefully. If the connection is lost, the client can automatically attempt to reconnect.
    
    ```jsx
    eventSource.onerror = function(event) {    console.error('SSE error:', event);    eventSource.close(); // Close the connection};
    ```
    
6. **Connection Termination:**
    - The connection can be terminated by either the client or the server.
    - Clients can close the connection using `eventSource.close()`.
    - Servers can close the connection by closing the underlying HTTP connection or by sending a special event message:
    
    ```
    event: goodbye
    data: {"message": "Server is closing the connection."}
    ```
    

Server-sent events provide a straightforward and efficient way to send real-time updates from the server to the client without complex libraries or frameworks. They are particularly well-suited for scenarios where the server needs to push updates to web clients in a unidirectional manner.

## Push, Polling, and Scale

SSE is the HTTP-native answer to **polling**: instead of each client repeatedly asking whether a resource changed, the client holds one HTTP connection open and the server writes an event only when something happens. The price is that the server must now keep state for every open connection and fan events out to all of them. A shared watcher in front of a versioned artifact can centralize the polling and let many clients block on that watcher, turning any poller into a push stream without every client touching the origin.

The C1B experiment applies this to National Weather Service alerts. A client subscribes to a county by opening a plain HTTP connection and leaving it open — for example `curl -N http://10.4.0.2/alerts/OKC109` — and the server responds with `Content-Type: text/event-stream`, sends `: subscribed`, and waits. When an alert lands for that county, every connection subscribed to it receives the same event:

```
event: alert
data: Tornado Warning until 6:15 PM
```

The scale accounting is the interesting part:

- **Per-connection state.** Every subscriber needs at least its packed client address, both TCP sequence numbers, the subscribed county, and a keepalive-age field — 101 bits in the demonstration, or about 13.4 bytes per slot in its hash table. This is small only because the stack is specialized; an ordinary kernel socket costs roughly 4 KB. See [Berkeley Socket](/view.html?p=notes/technica/computation/operating-system/linux/berkeley-socket.md).
- **Keepalive bandwidth.** At one billion connections, a 1 Gb/s link is 1 bit/s per connection in each direction. One 84-byte keepalive in each direction every 30 minutes consumes about 37% of the link; the demonstration's background sweep handles keepalives without a per-connection timer.
- **Fan-out latency.** An alert to a county with about a million subscribers must write roughly 400-byte events to all of them. The demonstration reports delivering to over a million subscribers on a real gigabit link, but alerting all billion connections would take well over an hour and a half because the link, not the CPU, is the limit.
- **TLS is out of reach at this scale.** The keys alone would be several times the size of the entire per-connection record.

For a general service, SSE's long-lived connections should be budgeted like any other persistent resource: connection counts, memory per connection, heartbeat traffic, reconnect storms, and fan-out write amplification all matter. See [Web Server](/view.html?p=notes/technica/computation/miscelanea/web-server.md) for the C10k–C1B scaling context.

## Server

```python
from flask import Flask, Responsefrom flask_cors import CORSimport timeapp = Flask(__name__)# Enable CORS for your entire Flask appcors = CORS(app, resources={r"/*": {"origins": "*"}})  # Replace "*" with your allowed origins# A list to store connected clients (you might want to use a more robust data structure in a production environment).clients = []@app.route('/')def hello_world():    return jsonify(message="Hello, CORS is enabled!")@app.route('/sse')def sse():    def event_stream():        clients.append("Client")  # Add the client to the list        try:            while True:                data = "Pedro Server Time: " + str(time.time())                yield f"data: {data}\n\n"  # Send the data as an SSE event                time.sleep(1)  # Simulate updates every 1 second        except GeneratorExit:            clients.remove("Client")  # Remove the client from the list when they disconnect    return Response(event_stream(), content_type='text/event-stream')if __name__ == '__main__':    app.run(debug=True)
```

## Client (Browser)

```html
<!DOCTYPE html><html><head>    <title>SSE Client</title></head><body>    <div id="sse-data"></div>    <script>        const eventSource = new EventSource('http://127.0.0.1:5000/sse');        eventSource.onmessage = function(event) {            const sseData = document.getElementById('sse-data');            sseData.innerHTML = event.data;        };        eventSource.onerror = function(event) {            console.error('SSE error:', event);            eventSource.close();        };    </script></body></html>
```

## Client (C)

```c
#include <stdio.h>#include <stdlib.h>#include <string.h>#include <unistd.h>#include <arpa/inet.h>#include <netinet/in.h>#include <netdb.h>#define SSE_ENDPOINT "http://127.0.0.1:5000/sse"void handleSSEData(const char *data) {    // Handle the incoming SSE data here    printf("Received SSE data: %s\n", data);}int main() {    // Parse the SSE_ENDPOINT URL    char hostname[128];    char path[256];    int port = 80;    if (sscanf(SSE_ENDPOINT, "http://%127[^:/]:%d/%255[^\n]", hostname, &port, path) != 3) {        printf("Invalid SSE_ENDPOINT format\n");        return 1;    }    // Create a socket    int sockfd = socket(AF_INET, SOCK_STREAM, 0);    if (sockfd < 0) {        perror("Error creating socket");        return 1;    }    struct hostent *server = gethostbyname(hostname);    if (server == NULL) {        perror("Error resolving hostname");        return 1;    }    struct sockaddr_in server_addr;    memset(&server_addr, 0, sizeof(server_addr));    server_addr.sin_family = AF_INET;    server_addr.sin_port = htons(port);    memcpy(&server_addr.sin_addr.s_addr, server->h_addr, server->h_length);    // Connect to the server    if (connect(sockfd, (struct sockaddr *)&server_addr, sizeof(server_addr)) < 0) {        perror("Error connecting to server");        return 1;    }    // Send the HTTP GET request    char request[256];    snprintf(request, sizeof(request), "GET /%s HTTP/1.1\r\nHost: %s:%d\r\nAccept: text/event-stream\r\n\r\n", path, hostname, port);    write(sockfd, request, strlen(request));    // Read and process SSE data    char buffer[1024];    ssize_t bytesRead;    while ((bytesRead = read(sockfd, buffer, sizeof(buffer))) > 0) {        buffer[bytesRead] = '\0';        // Split SSE events (lines separated by '\n')        char *line = strtok(buffer, "\n");        while (line != NULL) {            if (strlen(line) > 0) {                handleSSEData(line);            }            line = strtok(NULL, "\n");        }    }    // Close the socket and exit    close(sockfd);    return 0;}
```

## References

[Server Send Events (SSE)](https://en.wikipedia.org/wiki/Server-sent_events)
- Kyle Cascade. *Solving the 1 Billion Concurrent Connections (C1B) Problem On My Laptop* (2026-11-28). https://kyle.cascade.family/posts/solving-the-1-billion-concurrent-connections-c1b-problem-on-my-laptop/
- [vwatch](https://github.com/jolynch/vwatch)