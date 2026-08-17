from chatbot import get_chatbot_response

inputs = ['hi', 'joke', 'what is python', 'help', 'bye']
for s in inputs:
    print('You:', s)
    r = get_chatbot_response(s)
    if r == 'EXIT':
        print('\nRuleBot:', '<EXIT>')
        break
    print('\nRuleBot:', r)
