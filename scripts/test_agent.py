from shenova.agent import ShenovaAgent

agent = ShenovaAgent()
print('OK', 'tools:', sorted(list(agent.tools.keys())))
print('memory_saved_keys:', list(agent.memory._store.keys()))
