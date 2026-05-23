define j = Character("José")
define p = Character("Papagaio")
define a = Character("Alkmin")
define g = Character("Gerente")
define r = Character("Rodrigo")

image jose = "images/protaa.png"
image protad = "images/protad.png"
image joseformal = "images/joseformal.png"
image joseformalf = "images/joseformalf.png"
image joseformala = "images/joseformala.png"
image joseformalt = "images/joseformalt.png"
image rodrigof = "images/rodrigof.png"
image rodrigo = "images/rodrigo.png"
image papa = "images/papagaio.png"

image quarto = "images/quarto.png"
image corredor = "images/corredor.png"
image servidor = "images/servidor.png"
image empresa = "images/empresa.png"
image escritorio = "images/escritorio.png"
image escfogo = "images/escfogo.png"
image coordenacao = "images/coordenacao.png"

image alkmin = "images/alkmin.png"
image alkminp = "images/alkminp.png"

image gerente = "images/gerente.png"
image gerented = "images/gerented.png"

style destaque_texto:
    color "#00FF88"
    outlines [(2, "#000000", 0, 0)]
    size 40

transform sprite:
    yalign 1.0
    zoom 0.9
transform note:
    zoom 0.3

label start:

    scene quarto:
        zoom 1.5
    with fade

    play music "audio/quarto.mp3" volume 0.2

    show text "{=destaque_texto}06:00{/=destaque_texto}" as text at truecenter zorder 100 with dissolve

    pause

    hide text with dissolve

    show papa at right, sprite

    p "ACORDA, JOSÉ! PRIMEIRO DIA DE ESTÁGIO!"

    show protad at left, sprite

    j "…hnng…"

    p "Empresa Alckmin, lembra?"
    p "Seu futuro profissional? Dinheiro? Comida?"

label escolha_acordar:

    menu:
        "O que José faz?"

        "Acordar":

            jump intro_vm

        "Continuar dormindo":

            jump final_secreto

label final_secreto:

    show protad at left, sprite

    j "…Só mais um pouquinho…"

    show papa at right, sprite

    p "José…"
    p "José?"

    scene black
    with fade

    show text "{=destaque_texto}Algumas horas depois...{/=destaque_texto}" as text at truecenter zorder 100 with dissolve

    pause

    hide text with dissolve


    show text "{=destaque_texto}📳 CELULAR VIBRANDO 📳{/=destaque_texto}" as text at truecenter zorder 100 with dissolve

    pause

    hide text with dissolve


    show text """{=destaque_texto}
Mensagem — Alckmin

"José, você não apareceu."

"Infelizmente teremos que cancelar seu estágio."
    {/=destaque_texto}""" as text at truecenter zorder 100 with dissolve

    pause

    hide text with dissolve



    show papa at center, sprite
    with dissolve

    p "Bom..."
    p "Pelo menos você descansou."

    scene black

    show text "{=destaque_texto}FINAL SECRETO DESBLOQUEADO{/=destaque_texto}" as text at truecenter zorder 100 with dissolve

    pause

    hide text with dissolve


    show text "{=destaque_texto}A carreira mais curta da T.I{/=destaque_texto}" as text at truecenter zorder 100 with dissolve

    pause

    hide text with dissolve


    return

label intro_vm:

    scene quarto:
        zoom 1.5
    with fade

    show jose at left:
        zoom 1.3
        yalign 1.0

    j "Não posso fazer feio hoje."

    show papa at right, sprite

    p "Você literalmente acordou atrasado."


    j "Vou revisar meus arquivos rapidinho."

    show text "{=destaque_texto}José abre o notebook.{/=destaque_texto}" as text at truecenter zorder 100 with dissolve

    pause

    hide text with dissolve


    show text """{=destaque_texto}
ERRO:
Falha ao iniciar VM

Hypervisor indisponível
Erro de alocação de recursos
    {/=destaque_texto}""" as text at truecenter zorder 100 with dissolve

    pause

    hide text with dissolve

    show jose at left:
        zoom 1.3
        yalign 1.0

    j "Ah não..."

    show papa at right, sprite

    p "Primeiro dia de estágio e já brigando com máquina virtual."

    hide papa
    hide jose

    jump puzzle_vm_1

label puzzle_vm_1:

    menu:
        "O que José faz?"

        "Reiniciar notebook":

            show joseformal at left, sprite

            j "Talvez um reboot resolva."

            show papa at right, sprite

            p "A solução universal da T.I."

            show text "{=destaque_texto}Notebook reiniciando...{/=destaque_texto}" as text at truecenter zorder 100 with dissolve

            pause

            hide text with dissolve


            show text "{=destaque_texto}ERRO CONTINUA{/=destaque_texto}" as text at truecenter zorder 100 with dissolve

            pause

            hide text with dissolve


            show joseformal at left, sprite

            j "...Não resolveu."

            show papa at right, sprite

            p "Choque de realidade."

            jump puzzle_vm_1

        "Verificar o hypervisor e a VM":

            jump puzzle_vm_2

        "Reinstalar VM":

            show papa at right, sprite

            p "Excelente ideia."

            p "Reinstalar tudo 15 minutos antes do trabalho."

            jump puzzle_vm_1

label puzzle_vm_2:

    show joseformal at left, sprite

    j "Calma. Primeiro entender o problema."

    show text "{=destaque_texto}José abre o terminal Linux.{/=destaque_texto}" as text at truecenter zorder 100 with dissolve

    pause

    hide text with dissolve


    show text """{=destaque_texto}
virsh list --all

systemctl status hypervisor
    {/=destaque_texto}""" as text at truecenter zorder 100 with dissolve

    pause

    hide text with dissolve


    show text """{=destaque_texto}
Serviço ativo
Falha de alocação de memória
VM pausada
    {/=destaque_texto}""" as text at truecenter zorder 100 with dissolve

    pause

    hide text with dissolve


    show joseformal at left, sprite

    j "Então o hypervisor tá funcionando..."

    show papa at right, sprite

    p "Ou seja: o problema é outro, Sherlock Linux."

    show text "{=destaque_texto}José abre o monitor de recursos.{/=destaque_texto}" as text at truecenter zorder 100 with dissolve

    pause

    hide text with dissolve


    show text "{=destaque_texto}htop\nmemory_sync\nRAM: 94%%\nCPU: 88%%{/=destaque_texto}" as text at truecenter zorder 100 with dissolve

    pause

    hide text with dissolve


    show joseformal at left, sprite

    j "O que parece ser?"

    menu:
        "Vírus":

            show papa at right, sprite

            p "Claro."

            p "Tudo é vírus quando não sabemos o problema."

            jump puzzle_vm_2

        "Falha na alocação/realocação de memória":

            jump puzzle_vm_3

        "Problema de internet":

            show joseformal at left, sprite

            j "Talvez a VM dependa de conexão."

            show papa at right, sprite

            p "Internet ruim explica muita coisa..."

            p "Mas não RAM sumindo."

            jump puzzle_vm_2

label puzzle_vm_3:

    show joseformal at left, sprite

    j "Esse processo travou."

    j "Ele não tá liberando memória pro hypervisor."

    show papa at right, sprite

    p "Ou seja..."

    p "Tem um processo sequestrando sua RAM."

    show joseformal at left, sprite

    j "Beleza."

    j "O que eu faço agora?"

    menu:
        "Esperar resolver sozinho":

            show papa at right, sprite

            p "Sim."

            p "Porque computador trava e magicamente melhora."

            jump puzzle_vm_3

        "Encerrar processo e realocar memória":

            jump sucesso_vm

        "Reiniciar tudo novamente":

            show joseformal at left, sprite

            j "Talvez agora funcione..."

            show text "{=destaque_texto}Notebook reiniciando...{/=destaque_texto}" as text at truecenter zorder 100 with dissolve

            pause

            hide text with dissolve


            show text "{=destaque_texto}Mesmo erro.{/=destaque_texto}" as text at truecenter zorder 100 with dissolve

            pause

            hide text with dissolve


            show papa at right, sprite

            p "Definição de insistir no erro."
            jump puzzle_vm_3


label sucesso_vm:

    show text "{=destaque_texto}José abre o terminal.{/=destaque_texto}" as text at truecenter zorder 100 with dissolve

    pause

    hide text with dissolve


    show text """{=destaque_texto}
kill -9 memory_sync
    {/=destaque_texto}""" as text at truecenter zorder 100 with dissolve

    pause

    hide text with dissolve


    show text """{=destaque_texto}
free -h
    {/=destaque_texto}""" as text at truecenter zorder 100 with dissolve

    pause

    hide text with dissolve


    show text "{=destaque_texto}Uso de memória normalizado.{/=destaque_texto}" as text at truecenter zorder 100 with dissolve

    pause

    hide text with dissolve


    show text "{=destaque_texto}VM iniciada com sucesso.{/=destaque_texto}" as text at truecenter zorder 100 with dissolve

    pause

    hide text with dissolve


    hide joseformal

    show joseformalf at left:
        zoom 1.3
        yalign 1.0
    j "YES!"

    show papa at right, sprite

    p "Parabéns."

    p "Você venceu a batalha contra a RAM."

    hide joseformalf

    show joseformala at left:
        zoom 1.3
        yalign 1.0

    j "...Ferrou, estou atrasado..."

    show papa at right, sprite

    p "Agora corre."

    p "Se não vai perder o emprego que nem começou ainda."
    stop music fadeout 2.0
    hide joseformala
    hide papa

    show text "{=destaque_texto}José sai correndo para a empresa.{/=destaque_texto}" as text at truecenter zorder 100 with dissolve

    pause

    hide text with dissolve


    scene black
    with fade

label fase2_puzzle1:

scene  empresa:
    zoom 1.5
play music "audio/empresa.mp3" volume 0.2
"José corre pelos corredores da empresa."

show joseformal at left, sprite

j "Primeiro dia e eu já cheguei atrasado."

"José se aproxima do terminal de ponto."

show text "{=destaque_texto}Processando biometria...\nSincronizando registros...\nAguardando resposta...{/=destaque_texto}" as text at truecenter zorder 100 with dissolve

pause

hide text with dissolve

hide joseformal
show alkminp at right, sprite

a "José."

show joseformala at left:
    zoom 1.3
    yalign 1.0

j "ALCKMIN!"

show alkminp at right, sprite

a "Primeiro dia..."
a "Atrasado."

hide joseformala
show joseformalt at left:
    zoom 1.3
    yalign 1.0

j "...Foi mal."

show alkminp at right, sprite

a "Lamentável, jovem."

a "Mas talvez tenha uma chance de se redimir."

a "O sistema do ponto parou novamente."

a "Ninguém consegue registrar entrada."

a "Se conseguir resolver antes do expediente começar..."

a "Seu atraso será perdoado."

hide joseformalt
show joseformal at left, sprite

j "...Pode deixar comigo."

hide joseformal

label diagnostico:

"José observa o terminal do ponto eletrônico."

menu:
    "O que José faz?"

    "Reiniciar o terminal imediatamente":

        show joseformal at left, sprite

        j "Talvez um reboot resolva."

        "O sistema volta..."
        "...e trava novamente."

        "Funcionário" "Travou de novo!"

        hide joseformal
        show joseformala at left:
            zoom 1.3
            yalign 1.0

        j "...Tá, não era isso."

        hide joseformala

        jump diagnostico

    "Verificar logs/processos do sistema":

        show joseformal at left, sprite

        j "Antes de mexer, preciso entender."

        "José acessa os logs administrativos."

        "Resultado:"

        j "Espera..."

        show text """{=destaque_texto}
        Processo A aguardando acesso ao banco
        Processo B aguardando confirmação do Processo A

        STATUS: RECURSO BLOQUEADO
        {/=destaque_texto}""" as text at truecenter zorder 100 with dissolve

        pause

        hide text with dissolve


        j "Um processo tá esperando o outro."

        jump resolver_deadlock

    "Verificar internet":

        "Internet funcionando normalmente."

        show alkminp at right, sprite

        a "Sério?"

        jump diagnostico

    "Trocar cabos":

        show joseformal at left, sprite

        j "Não parece ser hardware."

        jump diagnostico

label resolver_deadlock:

show joseformal at left, sprite

j "Isso parece um..."

j "...Deadlock."

"O que José faz?"

menu:

    "Esperar sistema destravar sozinho":

        "Nada acontece."

        "Funcionários começam reclamar."

        show alkminp at right, sprite

        a "Lamentável, jovem."

        jump resolver_deadlock

    "Encerrar um dos processos bloqueados":

        "José acessa o terminal administrativo."

        show joseformal at left, sprite

        j "Se eu liberar um dos recursos..."

        "José encerra um dos processos presos."

        show text """{=destaque_texto}
        Biometria liberada
        Sistema sincronizado
        {/=destaque_texto}""" as text at truecenter zorder 100 with dissolve

        pause

        hide text with dissolve


        "Funcionário" "VOLTOU!"

        "A fila começa a andar."

    "Reiniciar servidor inteiro":

        "José reinicia o servidor."

        "O sistema eventualmente retorna."

        show alkminp at right, sprite

        a "Funcionou..."

        a "Mas perdeu tempo, jovem."

    "Formatar sistema":

        show joseformal at left, sprite

        j "...Talvez—"

        show alkminp at right, sprite

        a "Nem termine essa frase."

        jump resolver_deadlock

show alkminp at right, sprite

a "...Nem tão lamentável assim, jovem."

show joseformal at left, sprite

j "Então meu atraso..."

hide alkminp
show alkmin at right, sprite

a "Perdoado."

hide joseformal
show joseformalf at left:
    zoom 1.3
    yalign 1.0

a "Mas não se acostume."

hide joseformal
hide alkmin
stop music fadeout 2.0
label fase2_puzzle2_firewall:

scene  empresa:
    zoom 1.5
play music "audio/empcont.mp3" volume 0.2
"Algumas horas se passam."

show joseformal at left, sprite

j "Talvez esse dia não seja tão ruim assim."

show alkmin at right, sprite

a "José."

show joseformal at left, sprite

j "Pode falar."

hide alkmin
show alkminp at right, sprite

a "O gerente da empresa está tendo problemas no computador."

show joseformal at left, sprite

j "...Problemas do tipo?"

show alkminp at right, sprite

a "Segundo ele..."

a "'Nada funciona.'"

show joseformal at left, sprite

j "...Isso ajuda muito."

show alkminp at right, sprite

a "O computador está bloqueando acesso aos sistemas internos."

a "Emails não enviam, internet limitada."

a "E aparentemente ele está em completo estado de desespero."

hide joseformal
show joseformalt at left:
    zoom 1.3
    yalign 1.0

j "...E eu vou resolver?"

hide alkminp
show alkmin at right, sprite

a "Você resolveu o ponto."

a "Considere isso um novo teste."

hide joseformalt
show joseformal at left, sprite

j "Tá bom..."

hide alkmin
show alkminp at right, sprite

a "...E tente não explodir nada."

hide joseformal
show joseformala at left:
    zoom 1.3
    yalign 1.0

j "Como assim 'explodir'?"

hide alkminp
show alkmin at right, sprite

a "Experiência."

hide alkmin

scene escritorio:
    zoom 1.5

"José bate na porta."

g "ENTRA!"

show joseformal at left, sprite

"José abre lentamente."

show gerented at right:
    zoom 1.3
    yalign 1.0

g "FINALMENTE!"

g "Meu computador decidiu parar de funcionar no pior dia possível!"

hide gerente

"José olha para a tela."

show text """{=destaque_texto}
ATUALIZAÇÃO DE FIREWALL PENDENTE

Políticas de segurança incompatíveis.
Acesso temporariamente restrito.
{/=destaque_texto}""" as text at truecenter zorder 100 with dissolve

pause

hide text with dissolve


label firewall_diagnostico:

menu:
    "O que José faz?"

    "Reiniciar computador":

        "O computador reinicia."

        "A mesma mensagem aparece novamente."

        show joseformal at left, sprite

        j "...Não resolveu."

        jump firewall_diagnostico

    "Verificar logs e atualizar firewall":

        show joseformal at left, sprite

        j "Antes de mexer, preciso entender."

        "José abre o terminal Linux."

        show text """{=destaque_texto}
        sudo ufw status verbose
        {/=destaque_texto}""" as text at truecenter zorder 100 with dissolve

        pause

        hide text with dissolve


        "José verifica os logs."

        show text """{=destaque_texto}
        sudo journalctl -xe

        Firewall outdated
        Policy mismatch
        Update required
        {/=destaque_texto}""" as text at truecenter zorder 100 with dissolve

        pause

        hide text with dissolve


        j "Tá desatualizado."

        "José executa os comandos."

        show text """{=destaque_texto}
        sudo apt update
        sudo apt upgrade
        sudo systemctl restart ufw
        {/=destaque_texto}""" as text at truecenter zorder 100 with dissolve

        pause

        hide text with dissolve


        show text """{=destaque_texto}
        SISTEMA:
        FIREWALL UPDTED
        {/=destaque_texto}""" as text at truecenter zorder 100 with dissolve

        pause

        hide text with dissolve


        "Internet volta."

        "Sistema volta."

        "Emails sincronizam."

        hide joseformal
        show joseformalf at left:
            zoom 1.3
            yalign 1.0

        j "FUNCIONOU!"

        stop music fadeout 2.0

        scene escfogo:
            zoom 1.5
        play music "audio/fogo.mp3" volume 0.2
        show text "{=destaque_texto}FWOOOOOOOOOOSH 🔥🔥🔥🔥🔥🔥🔥{/=destaque_texto}" as text at truecenter zorder 100 with dissolve

        pause

        hide text with dissolve


        show joseformala at left:
            zoom 1.3
            yalign 1.0

        j "...Ahn."

        j "...Achei que firewall era só figura de linguagem."

        jump parede_fogo

    "Desativar firewall":

        show text """{=destaque_texto}
        CRITICAL SECURITY FAILURE
        {/=destaque_texto}""" as text at truecenter zorder 100 with dissolve

        pause

        hide text with dissolve


        scene black

        show text "{=destaque_texto}FINAL RUIM{/=destaque_texto}" as text at truecenter zorder 100 with dissolve

        pause

        hide text with dissolve


        show text "{=destaque_texto}Você descobriu por que não se desativa firewall.{/=destaque_texto}" as text at truecenter zorder 100 with dissolve

        pause

        hide text with dissolve


        return

    "Trocar cabo de internet":

        "José troca o cabo."

        "Nada muda."

        jump firewall_diagnostico

label parede_fogo:

menu:
    "O que José faz?"

    "Jogar água no computador":

        show joseformala at left:
            zoom 1.3
            yalign 1.0

        j "Vai que funciona."

        show text "{=destaque_texto}TZZZZZZT ⚡{/=destaque_texto}" as text at truecenter zorder 100 with dissolve

        pause

        hide text with dissolve


        show text "{=destaque_texto}🔥 O fogo aumenta.{/=destaque_texto}" as text at truecenter zorder 100 with dissolve

        pause

        hide text with dissolve


        j "...Péssima ideia."

        scene black

        show text "{=destaque_texto}FINAL RUIM{/=destaque_texto}" as text at truecenter zorder 100 with dissolve

        pause

        hide text with dissolve


        show text "{=destaque_texto}José morreu.{/=destaque_texto}" as text at truecenter zorder 100 with dissolve

        pause

        hide text with dissolve


        return

    "Reconfigurar o firewall no terminal Linux":

        hide joseformala
        show joseformal at left, sprite

        j "Se o firewall apareceu depois da atualização..."

        j "Talvez eu precise redefinir as regras."

        "José corre até o terminal."

        show text """{=destaque_texto}
        sudo ufw disable
        {/=destaque_texto}""" as text at truecenter zorder 100 with dissolve

        pause

        hide text with dissolve


        show text """{=destaque_texto}
        sudo ufw reset
        sudo ufw enable
        {/=destaque_texto}""" as text at truecenter zorder 100 with dissolve

        pause

        hide text with dissolve


        show text "{=destaque_texto}FWOOOO...{/=destaque_texto}" as text at truecenter zorder 100 with dissolve

        pause

        hide text with dissolve


        "O fogo desaparece."

        "Silêncio."

        show joseformal at left, sprite

        j "...Ok."

        j "...Isso foi estranho."

    "Abrir a janela":

        "José abre a janela."

        "O vento entra."

        "Nada muda."

        show joseformala at left:
            zoom 1.3
            yalign 1.0

        j "Parece que esse fogo não é pouca coisa."

        jump parede_fogo

    "Esperar apagar sozinho":

        show joseformala at left:
            zoom 1.3
            yalign 1.0

        j "Talvez seja temporário..."

        "20 segundos depois..."

        show text "{=destaque_texto}🔥🔥🔥🔥🔥{/=destaque_texto}" as text at truecenter zorder 100 with dissolve

        pause

        hide text with dissolve


        j "...Não é temporário."

        jump parede_fogo

scene  escritorio:
    zoom 1.5
stop music fadeout 2.0
"Som da porta abrindo rapidamente."

show gerente at right:
    zoom 1.3
    yalign 1.0

g "José?"

show joseformalf at left:
    zoom 1.3
    yalign 1.0

j "Opa."

show gerente at right:
    zoom 1.3
    yalign 1.0

g "...Você resolveu?"

show joseformalf at left:
    zoom 1.3
    yalign 1.0

j "Resolvi."
play music "audio/vitoria.mp3" volume 0.2
show gerente at right:
    zoom 1.3
    yalign 1.0

g "Caramba..."

g "Funcionou mesmo."

hide joseformalf
show joseformal at left, sprite

"José dá uma respirada aliviada."

show gerente at right:
    zoom 1.3
    yalign 1.0
g "Você salvou minha reunião."

g "Bom trabalho, garoto."

hide joseformal
hide gerente
stop music fadeout 2.0
label fase4_fatec:

    scene corredor:
        zoom 1.5
    with fade
    play music "audio/fatec.mp3" volume 0.2
    show text "{=destaque_texto}Faculdade — Noite{/=destaque_texto}" as text at truecenter zorder 100 with dissolve

    pause

    hide text with dissolve


    "Depois de um dia inteiro de trabalho na Alkmin Tecnologia..."

    "José finalmente chega à faculdade."

    "Cansado."

    "Com fome."

    "Mentalmente destruído."

    show joseformalt at left:
        zoom 1.3
        yalign 1.0

    j "Agora é só assistir aula e ir pra casa."

    "Corredor principal."

    show rodrigo at right:
        zoom 1.3
        yalign 1.0

    r "José!"

    hide joseformalt
    show joseformal at left, sprite

    j "Professor?"

    r "Você mexe com T.I, não mexe?"

    j "Hoje eu fui obrigado a mexer."

    r "Ótimo."

    r "O sistema da faculdade entrou em colapso."

    r "Os servidores pararam."

    r "O armazenamento da nuvem caiu."

    r "O sistema dos laboratórios travou."

    r "E os professores não conseguem acessar nada."

    hide joseformal
    show joseformala at left:
        zoom 1.3
        yalign 1.0

    j "Meus trabalhos estão aí dentro."

    r "Exatamente."

    r "Já tentamos resolver."

    r "O pessoal da T.I da faculdade tentou resolver."

    r "Os professores tentaram resolver."

    r "E ninguém conseguiu."

    hide joseformala
    show joseformalt at left:
        zoom 1.3
        yalign 1.0

    j "Então por que eu conseguiria?"

    r "Porque hoje você parece ter sobrevivido a coisas estranhas."
    stop music fadeout 2.0

    scene servidor:
        zoom 1.2
    with dissolve
    play music "audio/servidor.mp3" volume 0.2
    show text "{=destaque_texto}Laboratório Principal{/=destaque_texto}" as text at truecenter zorder 100 with dissolve

    pause

    hide text with dissolve


    show text """{=destaque_texto}
FALHA CRÍTICA DO SISTEMA

CLIENTES SEM RESPOSTA
CONCORRÊNCIA EXCESSIVA
PROCESSOS BLOQUEADOS
SERVIÇO DA NUVEM OFFLINE
    {/=destaque_texto}""" as text at truecenter zorder 100 with dissolve

    pause

    hide text with dissolve

label puzzle_fatec_1:

    show joseformal at left, sprite

    menu:
        "O que José faz?"

        "Reiniciar servidor":

            show rodrigo at right:
                zoom 1.3
                yalign 1.0

            r "PORQUE VOCÊ FEZ ISSO?!"

            hide joseformal
            show joseformalt at left:
                zoom 1.3
                yalign 1.0

            j "Vou arrumar..."

            hide joseformalt
            show joseformal at left, sprite

            jump puzzle_fatec_1

        "Verificar logs Linux e processos do servidor":

            jump puzzle_fatec_2

        "Esperar voltar sozinho":

            show rodrigo at right:
                zoom 1.3
                yalign 1.0

            r "Tá de sacanagem?"

            jump puzzle_fatec_1

        "Desligar tudo":

            show rodrigo at right:
                zoom 1.3
                yalign 1.0

            r "Nem pense nisso."

            jump puzzle_fatec_1

label puzzle_fatec_2:

    hide joseformalf
    show joseformal at left, sprite

    j "Ok..."

    show text "{=destaque_texto}José abre o terminal Linux.{/=destaque_texto}" as text at truecenter zorder 100 with dissolve

    pause

    hide text with dissolve


    show text """{=destaque_texto}
top

journalctl -xe
    {/=destaque_texto}""" as text at truecenter zorder 100 with dissolve

    pause

    hide text with dissolve


    show text """{=destaque_texto}
Deadlock detected
Concurrent access overload
Processes waiting resources
    """ as text at truecenter zorder 100 with dissolve

    pause

    hide text with dissolve


    j "Tem deadlock."

    j "E vários processos acessando os mesmos recursos."

    j "Problema de concorrência."

    "José percebe:"

    show text """{=destaque_texto}
• Processos travados (deadlock)

• Muitos clientes acessando ao mesmo tempo (concorrência)

• Comunicação cliente-servidor falhando
    {/=destaque_texto}""" as text at truecenter zorder 100 with dissolve

    pause

    hide text with dissolve

label puzzle_fatec_3:

    menu:
        "O que José faz?"

        "Encerrar processos travados e restaurar serviços cliente-servidor":

            jump sucesso_fatec

        "Reiniciar internet":

            show rodrigo at right:
                zoom 1.3
                yalign 1.0

            r "Acho que você não é a pessoa certa pra isso."

            jump puzzle_fatec_3

        "Formatar servidor":

            hide joseformal
            show joseformal at left, sprite

            j "Talvez eu tenha que format-"

            show rodrigo at right:
                zoom 1.3
                yalign 1.0

            r "Nem pense em continuar essa frase."

            jump puzzle_fatec_3

        "Ignorar logs":

            show rodrigo at right:
                zoom 1.3
                yalign 1.0

            r "Até porque o sistema vai voltar sozinho."

            jump puzzle_fatec_3

label sucesso_fatec:

    show text "{=destaque_texto}José corre até o terminal.{/=destaque_texto}" as text at truecenter zorder 100 with dissolve

    pause

    hide text with dissolve


    show text """{=destaque_texto}
kill -9 PID
    {/=destaque_texto}""" as text at truecenter zorder 100 with dissolve

    pause

    hide text with dissolve


    show text """{=destaque_texto}
systemctl restart database
systemctl restart cloud-sync
    {/=destaque_texto}""" as text at truecenter zorder 100 with dissolve

    pause

    hide text with dissolve


    show text """{=destaque_texto}
    TERMINAL:

    SERVIÇOS RESTAURADOS
    NUVEM ONLINE
    CONEXÕES NORMALIZADAS
    {/=destaque_texto}""" as text at truecenter zorder 100 with dissolve

    pause

    hide text with dissolve


    show text "{=destaque_texto}Os monitores do laboratório voltam lentamente.{/=destaque_texto}" as text at truecenter zorder 100 with dissolve

    pause

    hide text with dissolve


    show text "{=destaque_texto}SERVIDOR ONLINE{/=destaque_texto}" as text at truecenter zorder 100 with dissolve

    pause

    hide text with dissolve


    show rodrigo at right:
        zoom 1.3
        yalign 1.0
    r "...Funcionou."

    hide joseformala
    show joseformal at left, sprite

    j "Funcionou?"

    r "FUNCIONOU."

    show text "{=destaque_texto}Os alunos começam comemorar no corredor.{/=destaque_texto}" as text at truecenter zorder 100 with dissolve

    pause

    hide text with dissolve


    show text "{=destaque_texto}Os laboratórios voltam.{/=destaque_texto}" as text at truecenter zorder 100 with dissolve

    pause

    hide text with dissolve


    show text "{=destaque_texto}Os arquivos reaparecem.{/=destaque_texto}" as text at truecenter zorder 100 with dissolve

    pause

    hide text with dissolve


    hide joseformal
    show text "{=destaque_texto}Os monitores do laboratório voltam lentamente.{/=destaque_texto}" as text at truecenter zorder 100 with dissolve

pause

hide text with dissolve

"Os sistemas começam a responder novamente."

"Os servidores sincronizam."

"Os alunos conseguem acessar a nuvem novamente."

"Os professores começam comemorar no corredor."

show joseformal at left, sprite

j "...Acho que voltou."

show rodrigo at right:
    zoom 1.3
    yalign 1.0
r "Você resolveu?"

show joseformal at left, sprite

j "Acho que sim."

show text "{=destaque_texto}A porta do laboratório se abre lentamente.{/=destaque_texto}" as text at truecenter zorder 100 with dissolve

pause

hide text with dissolve

scene corredor:
    zoom 1.5

show alkmin at right, sprite
with dissolve

a "José."

show joseformala at left:
    zoom 1.3
    yalign 1.0

j "Professor?"

show rodrigo at center:
    zoom 1.3
    yalign 1.0

r "Seu aluno resolveu tudo."

show alkmin at right, sprite

a "..."

a "Nem tão lamentável assim, jovem."

hide alkmin
show joseformalf at left:
    zoom 1.3
    yalign 1.0

j "Finalmente um elogio."

show alkmin at right, sprite

a "Não se acostume."

stop music fadeout 2.0
scene black
with fade

show text "{=destaque_texto}Alguns dias depois...{/=destaque_texto}" as text at truecenter zorder 100 with dissolve

pause

hide text with dissolve

scene coordenacao:
    zoom 1.5
with fade

show rodrigof at right:
    zoom 1.3
    yalign 1.0

r "José."

r "Pela sua ajuda crucial durante o colapso dos sistemas..."

r "A faculdade decidiu lhe conceder um intercâmbio internacional."

show joseformalf at left:
    zoom 1.3
    yalign 1.0

j "SÉRIO???"
play music "audio/acabou.mp3" volume 0.2
show rodrigof at right:
    zoom 1.3
    yalign 1.0

r "Tudo pago."

show joseformalf:
    zoom 1.3
    yalign 1.0

j "AAAAAAAAAAAAAAAAH!"

scene corredor:
    zoom 1.5

show text "{=destaque_texto}José sai correndo e pulando pelo corredor da faculdade.{/=destaque_texto}" as text at truecenter zorder 100 with dissolve

pause

hide text with dissolve

show joseformalf at left:
    zoom 1.3
    yalign 1.0

j "EU CONSEGUI!"

scene black
with fade

show text "{=destaque_texto}FIM{/=destaque_texto}" as text at truecenter zorder 100 with dissolve

pause

hide text with dissolve

show text "{=destaque_texto}“Nem tão lamentável assim, jovem.”{/=destaque_texto}" as text at truecenter zorder 100 with dissolve

pause

hide text with dissolve

return
