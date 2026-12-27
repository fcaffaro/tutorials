# Code di messaggi con RabbitMQ

`rabbitmq_pika.ipynb` (2025): appunti sull'architettura a code di messaggi (producer, consumer, broker con exchange, code e binding) e un esempio con `pika`. Un producer pubblica gli ordini su un exchange `direct` con due chiavi di instradamento, `order.notify` e `order.report`. Un consumer lega la coda delle notifiche e conferma ogni messaggio (`basic_ack`).

Il broker si avvia in Docker (`rabbitmq:3-management`). L'interfaccia web è su `http://localhost:15672`, con le credenziali predefinite `guest`/`guest`.
