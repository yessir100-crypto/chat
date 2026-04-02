from flask import Flask, render_template_string, request
from flask_socketio import SocketIO, emit

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret!'
socketio = SocketIO(app, cors_allowed_origins="*")

# ---------------- HTML PAGE ----------------
page = '''
<!DOCTYPE html>
<html>
<head>
<title>Private Chat</title>
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<style>
body{
    margin:0;
    font-family: Arial, sans-serif;
    background:#e5ddd5;
}
.header{
    background:#075E54;
    color:white;
    padding:15px;
    text-align:center;
    font-size:22px;
    font-weight:bold;
    position:fixed;
    top:0;
    width:100%;
    z-index:1000;
}
#messages{
    margin-top:70px;
    padding:10px;
    height:calc(100vh - 130px);
    overflow-y:auto;
}
.msg{
    padding:10px 15px;
    border-radius:20px;
    margin:5px 0;
    max-width:70%;
    display:inline-block;
    clear:both;
}
.msg.you{
    background:#dcf8c6;
    float:right;
}
.msg.other{
    background:white;
    float:left;
}
.input-area{
    position:fixed;
    bottom:0;
    width:100%;
    display:flex;
    background:#f0f0f0;
    padding:5px;
    box-sizing:border-box;
}
input{
    flex:1;
    padding:15px;
    border-radius:25px;
    border:1px solid #ccc;
    outline:none;
}
button{
    padding:15px 20px;
    margin-left:5px;
    border:none;
    border-radius:25px;
    background:#075E54;
    color:white;
    font-weight:bold;
    cursor:pointer;
}
::-webkit-scrollbar { width:6px; }
::-webkit-scrollbar-thumb { background:#ccc; border-radius:3px; }
</style>
</head>
<body>

<div class="header">Private Chat</div>
<div id="messages"></div>

<div class="input-area">
<input id="message" placeholder="Type a message...">
<button onclick="sendMessage()">Send</button>
</div>

<script src="https://cdn.socket.io/4.6.1/socket.io.min.js"></script>
<script>
var username = prompt("Enter your username");
var chatPartner = prompt("Enter your partner's username");
var socket = io();

// receive messages
socket.on('private_message', function(data){
    if(data.sender === username || data.receiver === username){
        let box = document.getElementById('messages');
        let msgDiv = document.createElement('div');
        msgDiv.classList.add('msg');
        if(data.sender === username){
            msgDiv.classList.add('you');
        } else {
            msgDiv.classList.add('other');
        }
        msgDiv.innerHTML = "<b>" + data.sender + ":</b> " + data.msg;
        box.appendChild(msgDiv);
        box.scrollTop = box.scrollHeight;
    }
});

// send message
function sendMessage(){
    let input = document.getElementById("message");
    let msg = input.value.trim();
    if(msg !== ""){
        socket.emit('private_message', {sender: username, receiver: chatPartner, msg: msg});
        input.value = "";
    }
}
</script>

</body>
</html>
'''

# ---------------- ROUTE ----------------
@app.route('/')
def home():
    return render_template_string(page)

# ---------------- PRIVATE CHAT ----------------
@socketio.on('private_message')
def handle_private_message(data):
    # data = {sender: ..., receiver: ..., msg: ...}
    emit('private_message', data, broadcast=True)

# ---------------- RUN ----------------
if __name__ == '__main__':
    socketio.run(app, host='127.0.0.1', port=5000, debug=True)