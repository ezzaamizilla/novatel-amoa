#!/usr/bin/env python3
"""Génère deux fichiers BPMN 2.0 simplifiés (AS-IS / TO-BE) pour NovaTel."""
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent
NS = {
    "bpmn": "http://www.omg.org/spec/BPMN/20100524/MODEL",
    "bpmndi": "http://www.omg.org/spec/BPMN/20100524/DI",
    "dc": "http://www.omg.org/spec/DD/20100524/DC",
    "di": "http://www.omg.org/spec/DD/20100524/DI",
}


def build(process_id, name, lanes, nodes, flows):
    """nodes: (id, type, name, lane_id); flows: (id, source, target)."""
    lane_map = {lane_id: [] for lane_id, _ in lanes}
    for node_id, _, _, lane_id in nodes:
        lane_map[lane_id].append(node_id)

    xml = ['<?xml version="1.0" encoding="UTF-8"?>']
    xml.append(
        '<bpmn:definitions xmlns:bpmn="http://www.omg.org/spec/BPMN/20100524/MODEL" '
        'xmlns:bpmndi="http://www.omg.org/spec/BPMN/20100524/DI" '
        'xmlns:dc="http://www.omg.org/spec/DD/20100524/DC" '
        'xmlns:di="http://www.omg.org/spec/DD/20100524/DI" '
        'id="Definitions_1" targetNamespace="http://novatel.example/bpmn">'
    )
    xml.append(f'  <bpmn:process id="{process_id}" name="{escape(name)}" isExecutable="false">')
    xml.append('    <bpmn:laneSet id="LaneSet_1">')
    for lane_id, lane_name in lanes:
        xml.append(f'      <bpmn:lane id="{lane_id}" name="{escape(lane_name)}">')
        for ref in lane_map[lane_id]:
            xml.append(f'        <bpmn:flowNodeRef>{ref}</bpmn:flowNodeRef>')
        xml.append('      </bpmn:lane>')
    xml.append('    </bpmn:laneSet>')

    incoming = {node_id: [] for node_id, _, _, _ in nodes}
    outgoing = {node_id: [] for node_id, _, _, _ in nodes}
    for flow_id, source, target in flows:
        outgoing[source].append(flow_id)
        incoming[target].append(flow_id)

    for node_id, node_type, node_name, _ in nodes:
        tag = "startEvent" if node_type == "start" else "endEvent" if node_type == "end" else "task"
        xml.append(f'    <bpmn:{tag} id="{node_id}" name="{escape(node_name)}">')
        for flow_id in incoming[node_id]:
            xml.append(f'      <bpmn:incoming>{flow_id}</bpmn:incoming>')
        for flow_id in outgoing[node_id]:
            xml.append(f'      <bpmn:outgoing>{flow_id}</bpmn:outgoing>')
        xml.append(f'    </bpmn:{tag}>')

    for flow_id, source, target in flows:
        xml.append(f'    <bpmn:sequenceFlow id="{flow_id}" sourceRef="{source}" targetRef="{target}" />')

    xml.append('  </bpmn:process>')

    # Diagramme
    xml.append('  <bpmndi:BPMNDiagram id="BPMNDiagram_1">')
    xml.append(f'    <bpmndi:BPMNPlane id="BPMNPlane_1" bpmnElement="{process_id}">')
    positions = {}
    for index, (node_id, node_type, _, _) in enumerate(nodes):
        if node_type in ("start", "end"):
            w, h = 36, 36
            x, y = 80 + index * 180, 172
        else:
            w, h = 130, 60
            x, y = 80 + index * 180, 160
        positions[node_id] = (x, y, w, h)
        xml.append(f'      <bpmndi:BPMNShape id="{node_id}_di" bpmnElement="{node_id}">')
        xml.append(f'        <dc:Bounds x="{x}" y="{y}" width="{w}" height="{h}" />')
        xml.append('      </bpmndi:BPMNShape>')

    for flow_id, source, target in flows:
        sx, sy, sw, sh = positions[source]
        tx, ty, tw, th = positions[target]
        x1, y1 = sx + sw, sy + sh / 2
        x2, y2 = tx, ty + th / 2
        xml.append(f'      <bpmndi:BPMNEdge id="{flow_id}_di" bpmnElement="{flow_id}">')
        xml.append(f'        <di:waypoint x="{x1}" y="{y1}" />')
        if abs(y1 - y2) > 1:
            mid = (x1 + x2) / 2
            xml.append(f'        <di:waypoint x="{mid}" y="{y1}" />')
            xml.append(f'        <di:waypoint x="{mid}" y="{y2}" />')
        xml.append(f'        <di:waypoint x="{x2}" y="{y2}" />')
        xml.append('      </bpmndi:BPMNEdge>')
    xml.append('    </bpmndi:BPMNPlane>')
    xml.append('  </bpmndi:BPMNDiagram>')
    xml.append('</bpmn:definitions>')
    return "\n".join(xml) + "\n"


def main():
    as_is_nodes = [
        ("StartEvent_1", "start", "Début", "Lane_Client"),
        ("Task_Deposer", "task", "Déposer la réclamation", "Lane_Client"),
        ("Task_Identifier", "task", "Identifier le client", "Lane_Agent"),
        ("Task_Chercher", "task", "Chercher dans les outils", "Lane_Agent"),
        ("Task_Creer", "task", "Créer un ticket (parfois)", "Lane_Agent"),
        ("Task_Transferer", "task", "Transférer au back-office", "Lane_Agent"),
        ("Task_Investiguer", "task", "Investiguer", "Lane_Backoffice"),
        ("Task_Repondre", "task", "Répondre au client (parfois)", "Lane_Backoffice"),
        ("Task_Cloturer", "task", "Clôturer (parfois)", "Lane_Backoffice"),
        ("Task_Extraire", "task", "Extraire les données", "Lane_Reporting"),
        ("Task_Consolider", "task", "Consolider sous Excel", "Lane_Reporting"),
        ("EndEvent_1", "end", "Réclamation traitée ou perdue", "Lane_Reporting"),
    ]
    as_is_flows = [
        ("Flow_1", "StartEvent_1", "Task_Deposer"),
        ("Flow_2", "Task_Deposer", "Task_Identifier"),
        ("Flow_3", "Task_Identifier", "Task_Chercher"),
        ("Flow_4", "Task_Chercher", "Task_Creer"),
        ("Flow_5", "Task_Creer", "Task_Transferer"),
        ("Flow_6", "Task_Transferer", "Task_Investiguer"),
        ("Flow_7", "Task_Investiguer", "Task_Repondre"),
        ("Flow_8", "Task_Repondre", "Task_Cloturer"),
        ("Flow_9", "Task_Cloturer", "Task_Extraire"),
        ("Flow_10", "Task_Extraire", "Task_Consolider"),
        ("Flow_11", "Task_Consolider", "EndEvent_1"),
    ]

    to_be_nodes = [
        ("StartEvent_1", "start", "Début", "Lane_Client"),
        ("Task_Reclamation", "task", "Réclamation 4 canaux", "Lane_Client"),
        ("Task_Ticket", "task", "Ticket unique", "Lane_Systeme"),
        ("Task_Qualifier", "task", "Qualifier", "Lane_Agent"),
        ("Task_Traiter", "task", "Traiter avec la base de connaissances", "Lane_Agent"),
        ("Task_Cloturer", "task", "Clôturer", "Lane_Agent"),
        ("Task_CSAT", "task", "CSAT / Dashboard", "Lane_Superviseur"),
        ("EndEvent_1", "end", "Réclamation résolue", "Lane_Superviseur"),
    ]
    to_be_flows = [
        ("Flow_1", "StartEvent_1", "Task_Reclamation"),
        ("Flow_2", "Task_Reclamation", "Task_Ticket"),
        ("Flow_3", "Task_Ticket", "Task_Qualifier"),
        ("Flow_4", "Task_Qualifier", "Task_Traiter"),
        ("Flow_5", "Task_Traiter", "Task_Cloturer"),
        ("Flow_6", "Task_Cloturer", "Task_CSAT"),
        ("Flow_7", "Task_CSAT", "EndEvent_1"),
    ]

    as_is_lanes = [
        ("Lane_Client", "Client"),
        ("Lane_Agent", "Agent"),
        ("Lane_Backoffice", "Back-office"),
        ("Lane_Reporting", "Reporting"),
    ]
    to_be_lanes = [
        ("Lane_Client", "Client"),
        ("Lane_Agent", "Agent"),
        ("Lane_Systeme", "Système"),
        ("Lane_Superviseur", "Back-office / Superviseur"),
    ]

    (OUT / "as_is.bpmn").write_text(
        build("Process_AsIs", "AS-IS — Réclamations NovaTel", as_is_lanes, as_is_nodes, as_is_flows),
        encoding="utf-8",
    )
    (OUT / "to_be.bpmn").write_text(
        build("Process_ToBe", "TO-BE — Réclamations NovaTel", to_be_lanes, to_be_nodes, to_be_flows),
        encoding="utf-8",
    )
    print("BPMN générés :", OUT / "as_is.bpmn", OUT / "to_be.bpmn")


if __name__ == "__main__":
    main()
