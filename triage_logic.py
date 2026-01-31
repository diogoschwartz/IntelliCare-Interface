
class TriageLogic:
    def __init__(self):
        self.tree = {
            'root': {
                'question': 'Olá! Como você está se sentindo hoje?',
                'question_en': 'Hello! How are you feeling today?',
                'image': 'doctor_avatar_1769872806396.png',
                'options': {
                    'Iniciar Triagem': ('symptom_check', '🩺')
                }
            },
            'symptom_check': {
                'question': 'O que você está sentindo?',
                'question_en': 'What are you feeling?',
                'image': 'general_health_1769872881452.png',
                'options': {
                    'Dor': ('pain_location', '😖'),
                    'Mal-estar geral': ('general_weakness', '😵'), 
                    'Dificuldade Respiratória': ('breathing_issue', '😮‍💨') 
                }
            },
            'pain_location': {
                'question': 'Onde é a dor?',
                'question_en': 'Where is the pain?',
                'image': 'general_health_1769872881452.png', 
                'options': {
                    'Dor de Cabeça': ('additional_symptoms', '🤯'),
                    'Abdominal': ('result_green_gastro', '🤢'),
                    'Peito': ('result_red_cardio', '🫀'),
                    'Costas': ('result_green_trauma', '🔙')
                }
            },
            'additional_symptoms': {
                'question': 'Você tem mais algum sintoma?',
                'question_en': 'Do you have any other symptoms?',
                'image': 'headache_1769873440083.png', 
                'options': {
                    'Febre': ('result_yellow_fever', '🔥'),
                    'Tosse': ('result_yellow_resp', '😷'),
                    'Náusea': ('result_green_gastro', '🤢'),
                    'Nenhum outro': ('result_green_headache', '❌')
                }
            },
            
            # Temporary branches 
            'general_weakness': {'result': 'Acompanhamento', 'desc': 'Recomendamos repouso e hidratação. Se persistir, procure um médico.', 'priority': 'green', 'image': 'doctor_avatar_1769872806396.png'},
            'breathing_issue': {'result': 'ATENÇÃO', 'desc': 'Dificuldade respiratória requer avaliação médica.', 'priority': 'orange', 'image': 'chest_pain_1769872819123.png'},

            # Results
            'result_red_cardio': {'result': 'EMERGÊNCIA (Vermelho)', 'desc': 'Risco Cardíaco Iminente. Dirija-se à Sala de Emergência imediatamente.', 'priority': 'red', 'image': 'chest_pain_1769872819123.png'},
            'result_yellow_fever': {'result': 'URGENTE (Amarelo)', 'desc': 'Cefaleia com febre. Necessita avaliação para descartar infecções.', 'priority': 'yellow', 'image': 'flu_symptoms_1769872833736.png'},
            'result_yellow_resp': {'result': 'URGENTE (Amarelo)', 'desc': 'Cefaleia com tosse. Possível quadro viral ou sinusal.', 'priority': 'yellow', 'image': 'flu_symptoms_1769872833736.png'},
            'result_green_gastro': {'result': 'POUCO URGENTE (Verde)', 'desc': 'Sintomas gástricos leves.', 'priority': 'green', 'image': 'abdominal_pain_1769872848781.png'},
            'result_green_trauma': {'result': 'POUCO URGENTE (Verde)', 'desc': 'Dor muscular / Tensão.', 'priority': 'green', 'image': 'trauma_injury_1769872867183.png'},
            'result_green_headache': {'result': 'POUCO URGENTE (Verde)', 'desc': 'Cefaleia tensional provável. Medicação sintomática.', 'priority': 'green', 'image': 'headache_1769873440083.png'},
        }

    def get_node(self, node_id):
        return self.tree.get(node_id)
