import math
import json
import requests
from datetime import datetime, timedelta

API_KEY = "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"
GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"

class AIEngine:
    """AI-Powered Construction Cost & Timeline Prediction Engine"""
    
    # Fallback constants (used when API is unavailable)
    BASE_COST_PER_SQFT = {
        'basic': 850,
        'standard': 1250,
        'premium': 1900
    }
    
    LOCATION_MULTIPLIERS = {
        'tier1': 1.3,
        'tier2': 1.1,
        'tier3': 1.0,
        'rural': 0.9
    }
    
    WORKERS_PER_1000_SQFT = 8
    BASE_DAYS_PER_1000_SQFT = 15

    @staticmethod
    def detect_location_tier(location):
        """Auto-detect location tier based on city name"""
        tier1_cities = ['mumbai', 'delhi', 'bangalore', 'bengaluru', 'chennai', 'kolkata', 'hyderabad', 'pune']
        tier2_cities = ['ahmedabad', 'jaipur', 'lucknow', 'chandigarh', 'kochi', 'visakhapatnam']
        
        loc_lower = location.lower()
        for city in tier1_cities:
            if city in loc_lower:
                return 'tier1'
        for city in tier2_cities:
            if city in loc_lower:
                return 'tier2'
        return 'tier3'

    @classmethod
    def call_groq_api(cls, prompt, system_prompt=None):
        """Make a synchronous call to Groq API for AI predictions"""
        if system_prompt is None:
            system_prompt = """You are an expert construction cost estimator and project planner for Indian construction projects.
You provide accurate, detailed cost breakdowns and timelines based on project parameters.
Always respond with valid JSON only, no markdown or extra text."""
        
        headers = {
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "model": "llama-3.3-70b-versatile",
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": prompt}
            ],
            "temperature": 0.3,
            "max_tokens": 2048
        }
        
        try:
            response = requests.post(GROQ_API_URL, headers=headers, json=payload, timeout=30)
            
            if response.status_code == 200:
                result = response.json()
                content = result['choices'][0]['message']['content']
                return json.loads(content)
            else:
                print(f"Groq API Error: {response.status_code} - {response.text}")
                return None
        except Exception as e:
            print(f"API Call Failed: {str(e)}")
            return None

    @classmethod
    def predict_cost_ai(cls, data):
        """AI-powered cost prediction using Groq API"""
        area = float(data.get('area', 0))
        material_quality = data.get('materialQuality', 'standard')
        location = data.get('location', 'Mumbai')
        floors = int(data.get('floors', 1))
        construction_type = data.get('constructionType', 'contractor')
        project_type = data.get('projectType', 'House')
        
        location_tier = cls.detect_location_tier(location)
        
        prompt = f"""Analyze this construction project and provide detailed cost estimation:

Project Details:
- Area: {area} sq ft
- Location: {location} (Tier {1 if location_tier == 'tier1' else 2 if location_tier == 'tier2' else 3} city)
- Material Quality: {material_quality}
- Floors: {floors}
- Construction Type: {construction_type}
- Project Type: {project_type}

Respond with valid JSON only (no markdown):
{{
    "totalCost": {area * 2000},
    "costPerSqFt": 2000,
    "breakdown": {{
        "material": {area * 2000 * 0.4},
        "labor": {area * 2000 * 0.3},
        "equipment": {area * 2000 * 0.1},
        "electrical": {area * 2000 * 0.05},
        "plumbing": {area * 2000 * 0.05},
        "finishing": {area * 2000 * 0.05},
        "miscellaneous": {area * 2000 * 0.05},
        "addons": 0
    }},
    "factors": {{
        "locationTier": "{location_tier.title()}",
        "materialGrade": "{material_quality.title()}",
        "laborWages": "Standard for {location}",
        "marketConditions": "Stable"
    }},
    "costOptimization": [
        "Use locally sourced materials to reduce costs",
        "Consider hiring local skilled labor",
        "Optimize design to minimize waste"
    ],
    "regionalFactors": "{location} is a {location_tier.replace('tier', 'Tier ')} city with standard construction costs"
}}"""

        result = cls.call_groq_api(prompt)
        if result:
            return result
        
        return cls.predict_cost(data)

    @classmethod
    def predict_timeline_ai(cls, data, estimated_cost):
        """AI-powered timeline prediction using Groq API"""
        area = float(data.get('area', 0))
        floors = int(data.get('floors', 1))
        material_quality = data.get('materialQuality', 'standard')
        location = data.get('location', 'Mumbai')
        
        location_tier = cls.detect_location_tier(location)
        base_days = (area / 1000) * 120

        prompt = f"""Analyze this construction project and provide timeline estimation in valid JSON format (no markdown):

{{
    "totalDays": {int(base_days)},
    "totalWeeks": {round(base_days / 7, 1)},
    "totalMonths": {round(base_days / 30, 1)},
    "workersNeeded": {cls.calculate_workers(area)},
    "phases": [
        {{"Name": "Planning & Design", "duration": {int(base_days * 0.1)}, "cost": {estimated_cost * 0.1}, "startDay": 1, "endDay": {int(base_days * 0.1)}}},
        {{"Name": "Foundation", "duration": {int(base_days * 0.15)}, "cost": {estimated_cost * 0.15}, "startDay": {int(base_days * 0.1 + 1)}, "endDay": {int(base_days * 0.25)}}},
        {{"Name": "Structure", "duration": {int(base_days * 0.25)}, "cost": {estimated_cost * 0.25}, "startDay": {int(base_days * 0.25 + 1)}, "endDay": {int(base_days * 0.5)}}},
        {{"Name": "Roofing", "duration": {int(base_days * 0.15)}, "cost": {estimated_cost * 0.15}, "startDay": {int(base_days * 0.5 + 1)}, "endDay": {int(base_days * 0.65)}}},
        {{"Name": "Electrical & Plumbing", "duration": {int(base_days * 0.15)}, "cost": {estimated_cost * 0.15}, "startDay": {int(base_days * 0.65 + 1)}, "endDay": {int(base_days * 0.8)}, "dependencies": ["Structure"]}},
        {{"Name": "Finishing", "duration": {int(base_days * 0.2)}, "cost": {estimated_cost * 0.2}, "startDay": {int(base_days * 0.8 + 1)}, "endDay": {int(base_days)}}}
    ],
    "weatherConsiderations": "Plan for monsoon delays from June-September in {location}",
    "seasonalFactors": "Winter months offer better working conditions",
    "tips": ["Regular progress monitoring is essential", "Maintain buffer time for unexpected delays"]
}}"""

        result = cls.call_groq_api(prompt)
        if result:
            return result
        
        return cls.predict_timeline(data, estimated_cost)

    @classmethod
    def optimize_resources_ai(cls, data, estimated_cost, timeline_days):
        """AI-powered resource optimization using Groq API"""
        area = float(data.get('area', 0))
        budget = float(data.get('budget', 0))
        
        workers = cls.optimize_workers(area, timeline_days, budget)
        equipment = cls.optimize_equipment(area, int(data.get('floors', 1)), timeline_days)
        
        result = {
            'workers': workers,
            'equipment': equipment,
            'materials': cls.optimize_materials(data),
            'schedule': {
                'criticalPath': ['Foundation', 'Structure', 'Roofing'],
                'bottlenecks': ['Material delivery', 'Labor availability'],
                'optimization': 'Use parallel tasks where possible'
            },
            'costSavings': {
                'potentialSavings': estimated_cost * 0.1,
                'strategies': [
                    'Bulk material purchase',
                    'Efficient worker scheduling',
                    'Pre-fabrication where possible'
                ]
            }
        }
        
        return result

    @classmethod
    def detect_risks_ai(cls, data, estimated_cost, budget):
        """AI-powered risk detection using Groq API"""
        risks = []
        
        if budget and estimated_cost > float(budget) * 1.1:
            risks.append({
                'type': 'high',
                'category': 'financial',
                'title': 'Budget Overrun Risk',
                'description': f'Estimated cost exceeds budget by {((estimated_cost/float(budget))-1)*100:.1f}%',
                'probability': 'high',
                'impact': 'high',
                'mitigation': 'Consider reducing scope or increasing budget',
                'contingency': 'Prioritize essential features'
            })
        
        area = float(data.get('area', 0))
        if area > 5000:
            risks.append({
                'type': 'medium',
                'category': 'complexity',
                'title': 'Large Project Complexity',
                'description': 'Large projects require careful management',
                'probability': 'medium',
                'impact': 'medium',
                'mitigation': 'Hire experienced project manager',
                'contingency': 'Break into phases'
            })
        
        location = data.get('location', '')
        if 'mumbai' in location.lower() or 'kolkata' in location.lower():
            risks.append({
                'type': 'medium',
                'category': 'weather',
                'title': 'Monsoon Delays',
                'description': 'Heavy rains may cause construction delays',
                'probability': 'high',
                'impact': 'medium',
                'mitigation': 'Schedule critical work outside monsoon',
                'contingency': 'Add buffer time to timeline'
            })
        
        return {
            'risks': risks,
            'overallRiskScore': min(100, len(risks) * 25),
            'riskLevel': 'high' if len(risks) > 2 else 'medium' if len(risks) > 0 else 'low'
        }

    @classmethod
    def get_recommendations_ai(cls, data, estimated_cost, budget):
        """AI-powered smart recommendations"""
        recommendations = []
        area = float(data.get('area', 0))
        material_quality = data.get('materialQuality', 'standard')
        
        if budget and estimated_cost > float(budget):
            recommendations.append({
                'category': 'cost',
                'priority': 'high',
                'title': 'Reduce Construction Cost',
                'description': 'Consider switching to standard materials or optimizing design',
                'potentialSavings': estimated_cost - float(budget),
                'timeSavings': '0',
                'implementation': 'Review material specifications and design optimizations'
            })
        
        if area > 3000:
            recommendations.append({
                'category': 'time',
                'priority': 'medium',
                'title': 'Consider Pre-fabrication',
                'description': 'Pre-fabricated elements can reduce construction time significantly',
                'potentialSavings': 0,
                'timeSavings': '20-30 days',
                'implementation': 'Use pre-cast panels for walls and pre-fabricated roof trusses'
            })
        
        recommendations.append({
            'category': 'quality',
            'priority': 'medium',
            'title': 'Quality Assurance',
            'description': 'Regular inspections ensure construction quality',
            'potentialSavings': 0,
            'timeSavings': '0',
            'implementation': 'Schedule phase inspections with qualified engineer'
        })
        
        return {
            'recommendations': recommendations,
            'comparisons': [],
            'longTermValue': [
                'Energy-efficient design reduces operating costs',
                'Quality materials increase property value',
                'Proper ventilation improves living comfort'
            ]
        }

    # ============================================
    # FALLBACK METHODS (Rule-based calculations)
    # ============================================
    
    @classmethod
    def predict_cost(cls, data):
        """Fallback: Rule-based cost prediction"""
        area = float(data.get('area', 0))
        material_quality = data.get('materialQuality', 'standard')
        location = data.get('location', '')
        floors = int(data.get('floors', 1))
        construction_type = data.get('constructionType', 'contractor')
        
        base_cost = cls.BASE_COST_PER_SQFT.get(material_quality, 1250)
        location_tier = cls.detect_location_tier(location)
        location_multiplier = cls.LOCATION_MULTIPLIERS.get(location_tier, 1.0)
        floor_multiplier = 1 + (floors - 1) * 0.05
        
        type_adjustment = {
            'client': 0.90,
            'contractor': 1.0,
            'hybrid': 0.95
        }.get(construction_type, 1.0)
        
        total_base = area * base_cost * location_multiplier * floor_multiplier * type_adjustment
        
        addons_cost = 0
        if data.get('parking'):
            addons_cost += area * 0.1 * 500
        if data.get('garden'):
            addons_cost += area * 0.05 * 300
        if data.get('smartHome'):
            addons_cost += area * 10
        
        total_cost = total_base + addons_cost
        
        return {
            'totalCost': round(total_cost, 2),
            'costPerSqFt': round(total_cost / area, 2) if area > 0 else 0,
            'breakdown': {
                'material': round(total_cost * 0.55, 2),
                'labor': round(total_cost * 0.30, 2),
                'equipment': round(total_cost * 0.08, 2),
                'electrical': round(total_cost * 0.03, 2),
                'plumbing': round(total_cost * 0.02, 2),
                'finishing': round(total_cost * 0.02, 2),
                'miscellaneous': round(total_cost * 0.05, 2),
                'addons': round(addons_cost, 2)
            },
            'factors': {
                'locationTier': location_tier,
                'locationMultiplier': location_multiplier,
                'floorMultiplier': floor_multiplier,
                'typeAdjustment': type_adjustment
            },
            'costOptimization': [
                'Source materials from wholesale markets',
                'Use local labor to reduce costs',
                'Consider pre-fabricated elements'
            ]
        }

    @classmethod
    def predict_timeline(cls, data, estimated_cost):
        """Fallback: Rule-based timeline prediction"""
        area = float(data.get('area', 0))
        floors = int(data.get('floors', 1))
        
        base_days = (area / 1000) * cls.BASE_DAYS_PER_1000_SQFT
        floor_mult = 1 + (floors - 1) * 0.25
        quality_mult = {
            'basic': 1.0,
            'standard': 1.1,
            'premium': 1.25
        }.get(data.get('materialQuality', 'standard'), 1.1)
        
        total_days = base_days * floor_mult * quality_mult
        phases = cls.generate_phases(total_days, estimated_cost, floors)
        workers_needed = cls.calculate_workers(area)
        
        return {
            'totalDays': round(total_days),
            'totalWeeks': round(total_days / 7, 1),
            'totalMonths': round(total_days / 30, 1),
            'workersNeeded': workers_needed,
            'phases': phases,
            'weatherConsiderations': 'Plan for monsoon season delays in tropical regions',
            'seasonalFactors': 'Winter may slow curing; summer needs water management'
        }

    @classmethod
    def calculate_workers(cls, area):
        """Calculate required workers"""
        return math.ceil((area / 1000) * cls.WORKERS_PER_1000_SQFT)

    @classmethod
    def generate_phases(cls, total_days, estimated_cost, floors):
        """Generate phase-wise breakdown"""
        phase_percentages = {
            'Planning & Design': 0.08,
            'Foundation': 0.15,
            'Structure': 0.25,
            'Roofing': 0.12,
            'Walls & Windows': 0.15,
            'Electrical & Plumbing': 0.10,
            'Finishing': 0.15
        }
        
        if floors > 3:
            phase_percentages['Elevator/Lift'] = 0.05
            for key in phase_percentages:
                if key != 'Elevator/Lift':
                    phase_percentages[key] *= 0.95
        
        phases = []
        current_day = 0
        
        for phase_name, percentage in phase_percentages.items():
            phase_days = round(total_days * percentage)
            phase_cost = round(estimated_cost * percentage)
            
            phases.append({
                'name': phase_name,
                'duration': phase_days,
                'cost': phase_cost,
                'startDay': round(current_day + 1),
                'endDay': round(current_day + phase_days)
            })
            
            current_day += phase_days
        
        return phases

    @classmethod
    def detect_risks(cls, data, estimated_cost, budget):
        """Fallback: Rule-based risk detection"""
        risks = []
        area = float(data.get('area', 0))
        
        if budget:
            budget_float = float(budget)
            if estimated_cost > budget_float * 1.1:
                risks.append({
                    'type': 'high',
                    'category': 'budget',
                    'title': 'Budget Overrun Risk',
                    'description': f'Estimated cost exceeds budget by {((estimated_cost/budget_float)-1)*100:.1f}%',
                    'probability': 'high',
                    'impact': 'high',
                    'mitigation': 'Consider reducing scope or increasing budget',
                    'contingency': 'Reduce quality or postpone non-essential features'
                })
        
        if data.get('deadline'):
            try:
                deadline = datetime.strptime(data['deadline'], '%Y-%m-%d')
                start = datetime.strptime(data.get('startDate', datetime.now().strftime('%Y-%m-%d')), '%Y-%m-%d')
                available_days = (deadline - start).days
                required_days = (area / 1000) * 20
                
                if available_days < required_days * 0.8:
                    risks.append({
                        'type': 'high',
                        'category': 'timeline',
                        'title': 'Tight Deadline',
                        'description': 'Deadline is very tight for the project scope',
                        'probability': 'high',
                        'impact': 'high',
                        'mitigation': 'Increase workers and run parallel tasks',
                        'contingency': 'Negotiate extended deadline'
                    })
            except:
                pass
        
        floors = int(data.get('floors', 1))
        if floors > 5:
            risks.append({
                'type': 'high',
                'category': 'regulatory',
                'title': 'High-Rise Compliance',
                'description': 'Buildings above 5 floors require additional permits',
                'probability': 'medium',
                'impact': 'high',
                'mitigation': 'Engage with local authorities early',
                'contingency': 'Plan for permit delays'
            })
        
        return risks

    @classmethod
    def get_recommendations(cls, data, estimated_cost, budget):
        """Fallback: Rule-based recommendations"""
        recommendations = []
        area = float(data.get('area', 0))
        material_quality = data.get('materialQuality', 'standard')
        
        if budget and estimated_cost > float(budget):
            recommendations.append({
                'category': 'cost',
                'priority': 'high',
                'title': 'Reduce Construction Cost',
                'description': 'Consider these cost-saving measures',
                'potentialSavings': estimated_cost - float(budget),
                'implementation': 'Switch to standard materials or reduce area'
            })
        
        if area > 5000:
            recommendations.append({
                'category': 'time',
                'priority': 'medium',
                'title': 'Speed Up Construction',
                'description': 'For large projects, efficiency improvements save money',
                'timeSavings': '20-30 days possible',
                'implementation': 'Use pre-fabricated components'
            })
        
        return recommendations

    @classmethod
    def optimize_resources(cls, data, estimated_cost, timeline_days):
        """Fallback: Rule-based resource optimization"""
        area = float(data.get('area', 0))
        floors = int(data.get('floors', 1))
        budget = float(data.get('budget', 0))
        
        workers = cls.calculate_workers(area)
        total_labor_cost = workers * 800 * timeline_days
        
        return {
            'workers': {
                'total': workers,
                'byTrade': {
                    'masons': math.ceil(workers * 0.4),
                    'helpers': math.ceil(workers * 0.35),
                    'carpenters': math.ceil(workers * 0.1),
                    'electricians': math.ceil(workers * 0.05),
                    'plumbers': math.ceil(workers * 0.05),
                    'painters': math.ceil(workers * 0.05)
                },
                'costPerDay': workers * 800,
                'totalCost': total_labor_cost,
                'phaseDistribution': [
                    {'phase': 'Foundation', 'workers': math.ceil(workers * 1.2)},
                    {'phase': 'Structure', 'workers': workers},
                    {'phase': 'Finishing', 'workers': math.ceil(workers * 0.8)}
                ]
            },
            'equipment': {
                'items': [
                    {'name': 'Concrete Mixer', 'quantity': 1, 'rentalCost': 1000, 'duration': timeline_days},
                    {'name': 'Crane', 'quantity': 1 if floors > 3 else 0, 'rentalCost': 5000, 'duration': math.ceil(timeline_days * 0.4)}
                ],
                'totalCost': 1000 * timeline_days + (5000 * math.ceil(timeline_days * 0.4) if floors > 3 else 0)
            },
            'materials': {
                'items': [
                    {'name': 'Cement', 'quantity': math.ceil(area * 0.45), 'unitCost': 350, 'totalCost': area * 0.45 * 350},
                    {'name': 'Steel', 'quantity': area * 3, 'unitCost': 65, 'totalCost': area * 3 * 65},
                    {'name': 'Bricks', 'quantity': area * 7, 'unitCost': 6, 'totalCost': area * 42}
                ],
                'totalCost': estimated_cost * 0.55,
                'suppliers': ['Larsen & Toubro', 'UltraTech Cement', 'Tata Steel']
            },
            'schedule': {
                'criticalPath': ['Foundation', 'Structure', 'Roofing'],
                'bottlenecks': ['Monsoon season delays', 'Material availability'],
                'optimization': 'Run finishing work during structure phase where possible'
            },
            'costSavings': {
                'potentialSavings': estimated_cost * 0.1,
                'strategies': [
                    'Buy materials in bulk',
                    'Use local labor',
                    'Optimize worker scheduling'
                ]
            }
        }

    @classmethod
    def simulate_scenario(cls, data, changes):
        """Simulate 'what-if' scenarios"""
        modified_data = data.copy()
        modified_data.update(changes)
        
        cost_result = cls.predict_cost(modified_data)
        timeline_result = cls.predict_timeline(modified_data, cost_result['totalCost'])
        
        original_cost = cls.predict_cost(data)
        original_timeline = cls.predict_timeline(data, original_cost['totalCost'])
        
        cost_diff = cost_result['totalCost'] - original_cost['totalCost']
        days_diff = timeline_result['totalDays'] - original_timeline['totalDays']
        
        return {
            'scenario': changes,
            'results': {
                'newCost': cost_result['totalCost'],
                'newTimeline': timeline_result['totalDays'],
                'newWorkers': timeline_result['workersNeeded']
            },
            'comparison': {
                'costChange': round(cost_diff, 2),
                'costChangePercent': round((cost_diff / original_cost['totalCost']) * 100, 1) if original_cost['totalCost'] > 0 else 0,
                'daysChange': round(days_diff),
                'daysChangePercent': round((days_diff / original_timeline['totalDays']) * 100, 1) if original_timeline['totalDays'] > 0 else 0
            }
        }

    # ============================================
    # RESOURCE OPTIMIZATION METHODS
    # ============================================
    
    @classmethod
    def optimize_workers(cls, area, timeline_days, budget):
        """Optimize worker allocation"""
        base_workers = cls.calculate_workers(area)
        daily_labor_cost = 800
        
        min_workers = math.ceil(base_workers * 0.7)
        max_possible_workers = math.floor(budget / (daily_labor_cost * timeline_days)) if budget > 0 else base_workers * 2
        optimal_workers = min(max_possible_workers, max(min_workers, base_workers))
        
        phases = []
        if timeline_days > 90:
            phases.append({'phase': 'Foundation', 'workers': math.ceil(optimal_workers * 1.3), 'days': timeline_days * 0.25})
            phases.append({'phase': 'Structure', 'workers': optimal_workers, 'days': timeline_days * 0.40})
            phases.append({'phase': 'Finishing', 'workers': math.ceil(optimal_workers * 0.8), 'days': timeline_days * 0.35})
        else:
            phases.append({'phase': 'All Phases', 'workers': optimal_workers, 'days': timeline_days})
        
        return {
            'baseWorkers': base_workers,
            'recommendedWorkers': optimal_workers,
            'minWorkers': min_workers,
            'maxWorkers': max_possible_workers,
            'costPerDayPerWorker': daily_labor_cost,
            'totalCost': optimal_workers * daily_labor_cost * timeline_days,
            'phases': phases
        }
    
    @classmethod
    def optimize_equipment(cls, area, floors, timeline_days):
        """Select and optimize equipment"""
        equipment = []
        total_cost = 0
        
        if area > 3000:
            crane_qty = math.ceil(area / 10000) if floors > 3 else 1
            crane_cost = 5000 * timeline_days * crane_qty
            equipment.append({
                'name': 'Tower Crane',
                'quantity': crane_qty,
                'costPerDay': 5000,
                'totalCost': crane_cost
            })
            total_cost += crane_cost
        
        if area > 1500:
            excavator_cost = 3000 * math.ceil(timeline_days * 0.2)
            equipment.append({
                'name': 'Excavator',
                'quantity': 1,
                'costPerDay': 3000,
                'totalCost': excavator_cost
            })
            total_cost += excavator_cost
        
        mixer_qty = math.ceil(area / 5000)
        mixer_cost = 1000 * timeline_days * mixer_qty
        equipment.append({
            'name': 'Concrete Mixer',
            'quantity': mixer_qty,
            'costPerDay': 1000,
            'totalCost': mixer_cost
        })
        total_cost += mixer_cost
        
        if area > 2000:
            dumper_cost = 2000 * timeline_days
            equipment.append({
                'name': 'Dumper Truck',
                'quantity': 1,
                'costPerDay': 2000,
                'totalCost': dumper_cost
            })
            total_cost += dumper_cost
        
        compactor_cost = 800 * timeline_days * 2
        equipment.append({
            'name': 'Plate Compactor',
            'quantity': 2,
            'costPerDay': 800,
            'totalCost': compactor_cost
        })
        total_cost += compactor_cost
        
        return {
            'equipment': equipment,
            'totalCost': total_cost,
            'recommendation': 'Equipment rental is recommended over purchase for projects under 2 years'
        }
    
    @classmethod
    def optimize_materials(cls, data):
        """Optimize material selection"""
        quality = data.get('materialQuality', 'standard')
        area = float(data.get('area', 0))
        
        materials = {
            'cement': {
                'basic': {'brand': 'Local', 'price_per_bag': 280, 'bags_per_sqft': 0.4},
                'standard': {'brand': 'ACC/UltraTech', 'price_per_bag': 350, 'bags_per_sqft': 0.45},
                'premium': {'brand': 'Ambuja/Birla', 'price_per_bag': 420, 'bags_per_sqft': 0.5}
            },
            'steel': {
                'basic': {'grade': 'Fe 500', 'price_per_kg': 55, 'kg_per_sqft': 2.5},
                'standard': {'grade': 'Fe 500D', 'price_per_kg': 65, 'kg_per_sqft': 3},
                'premium': {'grade': 'Fe 550D', 'price_per_kg': 75, 'kg_per_sqft': 3.5}
            },
            'bricks': {
                'basic': {'type': 'Clay Bricks', 'price_per_1000': 5000, 'per_sqft': 8},
                'standard': {'type': 'Fly Ash Bricks', 'price_per_1000': 6000, 'per_sqft': 7},
                'premium': {'type': 'AAC Blocks', 'price_per_1000': 8000, 'per_sqft': 6}
            },
            'sand': {
                'basic': {'type': 'M-Sand', 'price_per_cuft': 40},
                'standard': {'type': 'River Sand', 'price_per_cuft': 55},
                'premium': {'type': 'Filtered Sand', 'price_per_cuft': 70}
            }
        }
        
        optimized = {}
        total_cost = 0
        
        for material, specs in materials.items():
            spec = specs.get(quality, specs['standard'])
            if material == 'cement':
                cost = spec['price_per_bag'] * spec['bags_per_sqft'] * area
            elif material == 'steel':
                cost = spec['price_per_kg'] * spec['kg_per_sqft'] * area
            elif material == 'bricks':
                cost = (spec['price_per_1000'] / 1000) * spec['per_sqft'] * area
            else:
                cost = spec['price_per_cuft'] * area * 0.5
            
            optimized[material] = {
                'specification': spec,
                'estimatedCost': round(cost, 2)
            }
            total_cost += cost
        
        return {
            'materials': optimized,
            'totalEstimatedCost': round(total_cost, 2),
            'supplierRecommendations': [
                'Source materials from authorized dealers',
                'Compare prices from 3+ suppliers',
                'Consider bulk purchase for 10-15% discount'
            ]
        }
    
    @classmethod
    def analyze_tradeoffs(cls, area, budget, timeline_days):
        """Analyze trade-offs between cost, time, and quality"""
        tradeoffs = []
        
        tradeoffs.append({
            'scenario': 'Budget Priority',
            'icon': '💰',
            'adjustments': {
                'quality': 'basic',
                'workers': cls.calculate_workers(area) * 0.8,
                'timeline': '+25% longer'
            },
            'pros': ['Lower initial investment', 'Reduced material costs'],
            'cons': ['Longer construction time', 'Lower durability'],
            'savings': '15-20% cost reduction'
        })
        
        tradeoffs.append({
            'scenario': 'Time Priority',
            'icon': '⏱️',
            'adjustments': {
                'quality': 'standard',
                'workers': cls.calculate_workers(area) * 1.5,
                'timeline': '-30% faster'
            },
            'pros': ['30% faster completion', 'Earlier possession'],
            'cons': ['15-20% higher cost', 'Need larger budget'],
            'extraCost': '₹' + str(round(area * 150)) + ' additional'
        })
        
        tradeoffs.append({
            'scenario': 'Quality Priority',
            'icon': '⭐',
            'adjustments': {
                'quality': 'premium',
                'workers': cls.calculate_workers(area),
                'timeline': '+20% longer'
            },
            'pros': ['Superior finish', 'Higher resale value', 'Better durability'],
            'cons': ['30-40% higher cost', 'Longer timeline'],
            'extraCost': '₹' + str(round(area * 400)) + ' additional'
        })
        
        return tradeoffs
