from flask import Flask, jsonify, request
from fuzzy import getFuzzy

app = Flask(__name__)

input_data = [37,80,30]
message = ''

@app.route('/storeFuzzy', methods=['POST'])
def input_():
    respon = request.json
    input_data[0] = respon['suhu']
    input_data[1] = respon['oksigen']
    input_data[2] = respon['jantung']
    print(input_data)
    return {'status': 'Command received'}, 200

@app.route('/getFuzzy', methods=['GET'])
def result_():
    message = getFuzzy(input_data[0], input_data[1], input_data[2])
    if(message == ''):
        message = "tidak ada potensi gejala"
    print(message)
    print(input_data)
    return message, 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)