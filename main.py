import services.DiscordNotificationService
import services.ChatGPTService
import services.AkahuService

def getTransactionDetails():
    transactionDump = services.AkahuService.getTransactions()
    gpt_text = services.ChatGPTService.chatgptText(transactionDump)
    services.DiscordNotificationService.sendDiscordMessage(gpt_text)

def main():
    getTransactionDetails()

main()