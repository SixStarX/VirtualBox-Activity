from pypresence import Presence
import time
import subprocess

CLIENT_ID = "SEU_CLIENT_ID_AQUI"

vm_start_time = None
last_vm_name = None

def get_running_vm():
    try:
        output = subprocess.check_output(
            ["VBoxManage", "list", "runningvms"],
            stderr=subprocess.DEVNULL,
            text=True
        )
        if output.strip():
            return output.split('"')[1]
    except:
        pass
    return None

def main_loop():
    global vm_start_time, last_vm_name

    rpc = Presence(CLIENT_ID)
    rpc.connect()

    while True:
        vm_name = get_running_vm()

        if vm_name:
            # VM acabou de iniciar ou mudou
            if vm_name != last_vm_name:
                vm_start_time = time.time()
                last_vm_name = vm_name

            rpc.update(
                state=f"Rodando: {vm_name}",
                details="Oracle VirtualBox",
                large_image="virtualbox",
                large_text="VirtualBox VM",
                start=vm_start_time
            )
        else:
            # Nenhuma VM rodando
            vm_start_time = None
            last_vm_name = None

            rpc.update(
                state="Nenhuma VM ativa",
                details="Oracle VirtualBox",
                large_image="virtualbox",
                large_text="VirtualBox"
            )

        time.sleep(15)
