
message = ["darn it", "this dang dang thing won't work", "lets fight one on one"]



def filter_messages(messages):
    new_message = []
    dangs = []
    for message in messages:
        words = message.split()
        message = ""
        dang = 0
        for i in range(0, len(words)):
            if words[i] == "dang":
                dang += 1
                continue
            elif i < len(words) -1:
               message += words[i] + " "
            else:
                message+= words[i]
                
        new_message.append(message)
        dangs.append(dang)

    return new_message, dangs
    

