from flask import Blueprint, request, jsonify
from app.services.ai_engine import AIEngine

project_bp = Blueprint('project', __name__)


@project_bp.route('/create-project', methods=['POST'])
def create_project():
    """Create a new project and run AI analysis"""
    data = request.json
    
    required = ['area', 'budget']
    for field in required:
        if not data.get(field):
            return jsonify({'error': f'{field} is required'}), 400
    
    try:
        # Run AI-Powered Cost Prediction (Groq API)
        cost_result = AIEngine.predict_cost_ai(data)
        
        # Run AI-Powered Timeline Prediction
        timeline_result = AIEngine.predict_timeline_ai(data, cost_result['totalCost'])
        
        # AI-Powered Risk Detection
        risks_result = AIEngine.detect_risks_ai(data, cost_result['totalCost'], data.get('budget'))
        risks = risks_result.get('risks', []) if risks_result else []
        
        # AI-Powered Recommendations
        recs_result = AIEngine.get_recommendations_ai(data, cost_result['totalCost'], data.get('budget'))
        recommendations = recs_result.get('recommendations', []) if recs_result else []
        
        # AI-Powered Resource Optimization
        resource_optimization = AIEngine.optimize_resources_ai(
            data,
            cost_result['totalCost'],
            timeline_result['totalDays']
        ) if timeline_result else {}
        
        # Save project to database
        project_id = None
        user_id = data.get('user_id')
        
        if user_id:
            try:
                from app.database import get_db
                import uuid
                
                project_id = f"PRJ-{uuid.uuid4().hex[:12].upper()}"
                
                with get_db() as conn:
                    cursor = conn.cursor()
                    cursor.execute('''
                        INSERT INTO projects 
                        (user_id, project_id, name, location, project_type, area, budget, 
                         material_quality, construction_type, status, total_cost, timeline_days,
                         start_date, deadline, parking, garden, smart_home)
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    ''', (
                        user_id,
                        project_id,
                        data.get('projectName', 'Untitled Project'),
                        data.get('location', ''),
                        data.get('projectType', 'House'),
                        float(data.get('area', 0)),
                        float(data.get('budget', 0)),
                        data.get('materialQuality', 'standard'),
                        data.get('constructionType', 'contractor'),
                        'planning',
                        cost_result['totalCost'],
                        timeline_result['totalDays'] if timeline_result else 0,
                        data.get('startDate', ''),
                        data.get('deadline', ''),
                        1 if data.get('parking') else 0,
                        1 if data.get('garden') else 0,
                        1 if data.get('smartHome') else 0
                    ))
                    
                    # Create initial milestones
                    phases = timeline_result.get('phases', []) if timeline_result else []
                    for i, phase in enumerate(phases):
                        cursor.execute('''
                            INSERT INTO milestones (project_id, name, phase_index, status, start_day, end_day)
                            VALUES (?, ?, ?, ?, ?, ?)
                        ''', (
                            project_id,
                            phase.get('name', f'Phase {i+1}'),
                            i,
                            'pending',
                            phase.get('startDay', i * 30 + 1),
                            phase.get('endDay', (i + 1) * 30)
                        ))
                    
                    # Create notification
                    cursor.execute('''
                        INSERT INTO notifications (user_id, project_id, notification_type, title, message)
                        VALUES (?, ?, 'system', 'Project Created with AI Analysis', ?)
                    ''', (user_id, project_id, f'Your project has been analyzed by AI. Estimated cost: ₹{cost_result["totalCost"]:,.0f}'))
                    
            except Exception as db_error:
                print(f"Database error: {db_error}")
        
        return jsonify({
            'success': True,
            'project_id': project_id,
            'ai_model': 'Groq LLama-3.3-70B',
            'project': {
                **data,
                'ai_estimated_cost': cost_result['totalCost'],
                'ai_estimated_timeline': timeline_result['totalDays'] if timeline_result else 0
            },
            'analysis': {
                'cost': cost_result,
                'timeline': timeline_result,
                'risks': risks,
                'recommendations': recommendations,
                'resourceOptimization': resource_optimization
            }
        }), 201
        
    except Exception as e:
        print(f"AI Error: {str(e)}")
        # Fallback to rule-based if AI fails
        return fallback_create_project(data)


def fallback_create_project(data):
    """Fallback when AI is unavailable"""
    cost_result = AIEngine.predict_cost(data)
    timeline_result = AIEngine.predict_timeline(data, cost_result['totalCost'])
    risks = AIEngine.detect_risks(data, cost_result['totalCost'], data.get('budget'))
    recommendations = AIEngine.get_recommendations(data, cost_result['totalCost'], data.get('budget'))
    resource_optimization = AIEngine.optimize_resources(data, cost_result['totalCost'], timeline_result['totalDays'])
    
    project_id = None
    user_id = data.get('user_id')
    
    if user_id:
        try:
            from app.database import get_db
            import uuid
            project_id = f"PRJ-{uuid.uuid4().hex[:12].upper()}"
            
            with get_db() as conn:
                cursor = conn.cursor()
                cursor.execute('''
                    INSERT INTO projects 
                    (user_id, project_id, name, location, project_type, area, budget, 
                     material_quality, construction_type, status, total_cost, timeline_days,
                     start_date, deadline, parking, garden, smart_home)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ''', (
                    user_id,
                    project_id,
                    data.get('projectName', 'Untitled Project'),
                    data.get('location', ''),
                    data.get('projectType', 'House'),
                    float(data.get('area', 0)),
                    float(data.get('budget', 0)),
                    data.get('materialQuality', 'standard'),
                    data.get('constructionType', 'contractor'),
                    'planning',
                    cost_result['totalCost'],
                    timeline_result['totalDays'],
                    data.get('startDate', ''),
                    data.get('deadline', ''),
                    1 if data.get('parking') else 0,
                    1 if data.get('garden') else 0,
                    1 if data.get('smartHome') else 0
                ))
        except:
            pass
    
    return jsonify({
        'success': True,
        'project_id': project_id,
        'ai_model': 'Rule-based (fallback)',
        'project': {
            **data,
            'ai_estimated_cost': cost_result['totalCost'],
            'ai_estimated_timeline': timeline_result['totalDays']
        },
        'analysis': {
            'cost': cost_result,
            'timeline': timeline_result,
            'risks': risks,
            'recommendations': recommendations,
            'resourceOptimization': resource_optimization
        }
    }), 201


@project_bp.route('/predict-cost', methods=['POST'])
def predict_cost():
    """Get AI-powered cost prediction"""
    data = request.json
    
    if not data.get('area'):
        return jsonify({'error': 'area is required'}), 400
    
    try:
        result = AIEngine.predict_cost_ai(data)
        return jsonify({
            'success': True,
            'ai_model': 'Groq LLama-3.3-70B',
            'cost': result
        })
    except Exception as e:
        print(f"AI Cost Prediction Error: {e}")
        return jsonify({
            'success': True,
            'ai_model': 'Rule-based (fallback)',
            'cost': AIEngine.predict_cost(data)
        })


@project_bp.route('/predict-timeline', methods=['POST'])
def predict_timeline():
    """Get AI-powered timeline prediction"""
    data = request.json
    
    if not data.get('area'):
        return jsonify({'error': 'area is required'}), 400
    
    try:
        cost_result = AIEngine.predict_cost(data)
        result = AIEngine.predict_timeline_ai(data, cost_result['totalCost'])
        return jsonify({
            'success': True,
            'ai_model': 'Groq LLama-3.3-70B',
            'timeline': result
        })
    except Exception as e:
        print(f"AI Timeline Prediction Error: {e}")
        return jsonify({
            'success': True,
            'ai_model': 'Rule-based (fallback)',
            'timeline': AIEngine.predict_timeline(data, 0)
        })


@project_bp.route('/detect-risks', methods=['POST'])
def detect_risks():
    """Get AI-powered risk detection"""
    data = request.json
    
    if not data.get('area') or not data.get('budget'):
        return jsonify({'error': 'area and budget are required'}), 400
    
    try:
        cost_result = AIEngine.predict_cost(data)
        result = AIEngine.detect_risks_ai(data, cost_result['totalCost'], data.get('budget'))
        return jsonify({
            'success': True,
            'ai_model': 'Groq LLama-3.3-70B',
            'risks': result.get('risks', []),
            'riskScore': result.get('overallRiskScore', 0),
            'riskLevel': result.get('riskLevel', 'unknown')
        })
    except Exception as e:
        print(f"AI Risk Detection Error: {e}")
        return jsonify({
            'success': True,
            'ai_model': 'Rule-based (fallback)',
            'risks': AIEngine.detect_risks(data, 0, data.get('budget'))
        })


@project_bp.route('/simulate', methods=['POST'])
def simulate():
    """Simulate 'what-if' scenarios"""
    data = request.json
    changes = request.json.get('changes', {})
    
    if not data.get('area'):
        return jsonify({'error': 'area is required'}), 400
    
    try:
        result = AIEngine.simulate_scenario(data, changes)
        return jsonify({
            'success': True,
            'simulation': result
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@project_bp.route('/recommendations', methods=['POST'])
def recommendations():
    """Get AI-powered recommendations"""
    data = request.json
    
    if not data.get('area'):
        return jsonify({'error': 'area is required'}), 400
    
    try:
        cost_result = AIEngine.predict_cost(data)
        result = AIEngine.get_recommendations_ai(data, cost_result['totalCost'], data.get('budget'))
        return jsonify({
            'success': True,
            'ai_model': 'Groq LLama-3.3-70B',
            'recommendations': result.get('recommendations', []),
            'comparisons': result.get('comparisons', []),
            'longTermValue': result.get('longTermValue', [])
        })
    except Exception as e:
        print(f"AI Recommendations Error: {e}")
        return jsonify({
            'success': True,
            'ai_model': 'Rule-based (fallback)',
            'recommendations': AIEngine.get_recommendations(data, 0, data.get('budget'))
        })


@project_bp.route('/phases', methods=['POST'])
def get_phases():
    """Get phase-wise breakdown with AI analysis"""
    data = request.json
    
    if not data.get('area'):
        return jsonify({'error': 'area is required'}), 400
    
    try:
        cost_result = AIEngine.predict_cost(data)
        timeline = AIEngine.predict_timeline_ai(data, cost_result['totalCost'])
        
        return jsonify({
            'success': True,
            'ai_model': 'Groq LLama-3.3-70B',
            'phases': timeline.get('phases', []),
            'summary': {
                'totalDays': timeline.get('totalDays'),
                'totalCost': cost_result['totalCost'],
                'weatherConsiderations': timeline.get('weatherConsiderations', ''),
                'seasonalFactors': timeline.get('seasonalFactors', '')
            }
        })
    except Exception as e:
        print(f"AI Phases Error: {e}")
        cost_result = AIEngine.predict_cost(data)
        timeline = AIEngine.predict_timeline(data, cost_result['totalCost'])
        return jsonify({
            'success': True,
            'ai_model': 'Rule-based (fallback)',
            'phases': timeline.get('phases', []),
            'summary': {
                'totalDays': timeline.get('totalDays'),
                'totalCost': cost_result['totalCost']
            }
        })


@project_bp.route('/optimize', methods=['POST'])
def optimize():
    """Get AI-powered optimization suggestions"""
    data = request.json
    
    if not data.get('area'):
        return jsonify({'error': 'area is required'}), 400
    
    try:
        cost_result = AIEngine.predict_cost(data)
        timeline_result = AIEngine.predict_timeline_ai(data, cost_result['totalCost'])
        resources = AIEngine.optimize_resources_ai(data, cost_result['totalCost'], timeline_result.get('totalDays', 100))
        
        scenarios = []
        fast_scenario = AIEngine.simulate_scenario(data, {'quickDeadline': True})
        scenarios.append({
            'name': 'Faster Completion',
            'description': 'Add more workers to speed up',
            'result': fast_scenario
        })
        
        cheap_scenario = AIEngine.simulate_scenario(data, {'materialQuality': 'basic'})
        scenarios.append({
            'name': 'Cost Reduction',
            'description': 'Switch to basic materials',
            'result': cheap_scenario
        })
        
        hybrid_scenario = AIEngine.simulate_scenario(data, {'constructionType': 'hybrid'})
        scenarios.append({
            'name': 'Hybrid Model',
            'description': 'Split material responsibility',
            'result': hybrid_scenario
        })
        
        return jsonify({
            'success': True,
            'ai_model': 'Groq LLama-3.3-70B',
            'current': {
                'cost': cost_result['totalCost'],
                'timeline': timeline_result.get('totalDays', 0),
                'workers': timeline_result.get('workersNeeded', 0)
            },
            'resources': resources,
            'scenarios': scenarios
        })
    except Exception as e:
        print(f"AI Optimize Error: {e}")
        cost_result = AIEngine.predict_cost(data)
        timeline_result = AIEngine.predict_timeline(data, cost_result['totalCost'])
        return jsonify({
            'success': True,
            'ai_model': 'Rule-based (fallback)',
            'current': {
                'cost': cost_result['totalCost'],
                'timeline': timeline_result['totalDays'],
                'workers': timeline_result['workersNeeded']
            },
            'resources': AIEngine.optimize_resources(data, cost_result['totalCost'], timeline_result['totalDays']),
            'scenarios': []
        })


@project_bp.route('/resource-optimization', methods=['POST'])
def resource_optimization():
    """Get complete AI-powered resource optimization plan"""
    data = request.json
    
    if not data.get('area'):
        return jsonify({'error': 'area is required'}), 400
    
    try:
        cost_result = AIEngine.predict_cost(data)
        timeline_result = AIEngine.predict_timeline_ai(data, cost_result['totalCost'])
        resources = AIEngine.optimize_resources_ai(
            data,
            cost_result['totalCost'],
            timeline_result['totalDays']
        )
        
        return jsonify({
            'success': True,
            'ai_model': 'Groq LLama-3.3-70B',
            'projectSummary': {
                'area': data.get('area'),
                'estimatedCost': cost_result['totalCost'],
                'timeline': timeline_result.get('totalDays', 0),
                'workers': timeline_result.get('workersNeeded', 0)
            },
            'resourceOptimization': resources
        })
    except Exception as e:
        print(f"AI Resource Optimization Error: {e}")
        cost_result = AIEngine.predict_cost(data)
        timeline_result = AIEngine.predict_timeline(data, cost_result['totalCost'])
        return jsonify({
            'success': True,
            'ai_model': 'Rule-based (fallback)',
            'projectSummary': {
                'area': data.get('area'),
                'estimatedCost': cost_result['totalCost'],
                'timeline': timeline_result['totalDays'],
                'workers': timeline_result['workersNeeded']
            },
            'resourceOptimization': AIEngine.optimize_resources(data, cost_result['totalCost'], timeline_result['totalDays'])
        })


@project_bp.route('/worker-plan', methods=['POST'])
def worker_plan():
    """Get detailed worker optimization plan"""
    data = request.json
    
    if not data.get('area'):
        return jsonify({'error': 'area is required'}), 400
    
    try:
        cost_result = AIEngine.predict_cost(data)
        timeline_result = AIEngine.predict_timeline_ai(data, cost_result['totalCost'])
        budget = float(data.get('budget', 0))
        
        workers = AIEngine.optimize_workers(
            data.get('area'),
            timeline_result.get('totalDays', 100),
            budget
        )
        
        return jsonify({
            'success': True,
            'ai_model': 'Groq LLama-3.3-70B',
            'workers': workers
        })
    except Exception as e:
        print(f"AI Worker Plan Error: {e}")
        cost_result = AIEngine.predict_cost(data)
        timeline_result = AIEngine.predict_timeline(data, cost_result['totalCost'])
        return jsonify({
            'success': True,
            'ai_model': 'Rule-based (fallback)',
            'workers': AIEngine.optimize_workers(data.get('area'), timeline_result['totalDays'], data.get('budget', 0))
        })


@project_bp.route('/equipment-plan', methods=['POST'])
def equipment_plan():
    """Get equipment optimization plan"""
    data = request.json
    
    if not data.get('area'):
        return jsonify({'error': 'area is required'}), 400
    
    try:
        cost_result = AIEngine.predict_cost(data)
        timeline_result = AIEngine.predict_timeline_ai(data, cost_result['totalCost'])
        
        equipment = AIEngine.optimize_equipment(
            data.get('area'),
            int(data.get('floors', 1)),
            timeline_result.get('totalDays', 100)
        )
        
        return jsonify({
            'success': True,
            'ai_model': 'Groq LLama-3.3-70B',
            'equipment': equipment
        })
    except Exception as e:
        print(f"AI Equipment Plan Error: {e}")
        cost_result = AIEngine.predict_cost(data)
        timeline_result = AIEngine.predict_timeline(data, cost_result['totalCost'])
        return jsonify({
            'success': True,
            'ai_model': 'Rule-based (fallback)',
            'equipment': AIEngine.optimize_equipment(data.get('area'), int(data.get('floors', 1)), timeline_result['totalDays'])
        })


@project_bp.route('/material-plan', methods=['POST'])
def material_plan():
    """Get material optimization plan"""
    data = request.json
    
    if not data.get('area'):
        return jsonify({'error': 'area is required'}), 400
    
    try:
        materials = AIEngine.optimize_materials(data)
        return jsonify({
            'success': True,
            'materials': materials
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@project_bp.route('/tradeoffs', methods=['POST'])
def tradeoffs():
    """Analyze cost vs time vs quality tradeoffs"""
    data = request.json
    
    if not data.get('area'):
        return jsonify({'error': 'area is required'}), 400
    
    try:
        tradeoffs = AIEngine.analyze_tradeoffs(
            data.get('area'),
            data.get('budget', 0),
            data.get('timeline', 100)
        )
        
        return jsonify({
            'success': True,
            'tradeoffs': tradeoffs
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@project_bp.route('/update-project', methods=['POST'])
def update_project():
    """Update an existing project"""
    data = request.json
    
    if not data.get('project_id'):
        return jsonify({'error': 'project_id is required'}), 400
    
    try:
        from app.database import get_db
        
        with get_db() as conn:
            cursor = conn.cursor()
            
            cursor.execute("SELECT * FROM projects WHERE project_id = ?", (data['project_id'],))
            project = cursor.fetchone()
            
            if not project:
                return jsonify({'error': 'Project not found'}), 404
            
            update_fields = []
            update_values = []
            
            field_mapping = {
                'name': 'name',
                'location': 'location',
                'projectType': 'project_type',
                'area': 'area',
                'budget': 'budget',
                'materialQuality': 'material_quality',
                'constructionType': 'construction_type',
                'startDate': 'start_date',
                'deadline': 'deadline',
                'status': 'status',
                'parking': 'parking',
                'garden': 'garden',
                'smartHome': 'smart_home'
            }
            
            for camel_field, snake_field in field_mapping.items():
                if data.get(camel_field) is not None:
                    update_fields.append(f"{snake_field} = ?")
                    if snake_field in ['parking', 'garden', 'smart_home']:
                        update_values.append(1 if data[camel_field] else 0)
                    else:
                        update_values.append(data[camel_field])
            
            if update_fields:
                update_fields.append('updated_at = CURRENT_TIMESTAMP')
                update_values.append(data['project_id'])
                cursor.execute(f"UPDATE projects SET {', '.join(update_fields)} WHERE project_id = ?", update_values)
                
                cursor.execute('''
                    INSERT INTO notifications (user_id, project_id, notification_type, title, message)
                    VALUES (?, ?, 'system', 'Project Updated', ?)
                ''', (project['user_id'], data['project_id'], 'Your project has been updated successfully.'))
        
        return jsonify({
            'success': True,
            'message': 'Project updated successfully'
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@project_bp.route('/complete-project', methods=['POST'])
def complete_project():
    """Mark a project as completed"""
    data = request.json
    
    if not data.get('project_id'):
        return jsonify({'error': 'project_id is required'}), 400
    
    try:
        from app.database import get_db
        
        with get_db() as conn:
            cursor = conn.cursor()
            
            cursor.execute("SELECT * FROM projects WHERE project_id = ?", (data['project_id'],))
            project = cursor.fetchone()
            
            if not project:
                return jsonify({'error': 'Project not found'}), 404
            
            cursor.execute("""
                UPDATE projects 
                SET status = 'completed', updated_at = CURRENT_TIMESTAMP 
                WHERE project_id = ?
            """, (data['project_id'],))
            
            cursor.execute("""
                UPDATE milestones 
                SET status = 'completed', progress = 100 
                WHERE project_id = ?
            """, (data['project_id'],))
            
            cursor.execute('''
                INSERT INTO notifications (user_id, project_id, notification_type, title, message)
                VALUES (?, ?, 'milestone', 'Project Completed!', ?)
            ''', (project['user_id'], data['project_id'], 'Congratulations! Your construction project has been completed.'))
            
            cursor.execute('''
                INSERT INTO activities (project_id, activity_type, description)
                VALUES (?, 'milestone', 'Project marked as completed')
            ''', (data['project_id'],))
        
        return jsonify({
            'success': True,
            'message': 'Project marked as completed'
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@project_bp.route('/uncomplete-project', methods=['POST'])
def uncomplete_project():
    """Mark a completed project back to in_progress"""
    data = request.json
    
    if not data.get('project_id'):
        return jsonify({'error': 'project_id is required'}), 400
    
    try:
        from app.database import get_db
        
        with get_db() as conn:
            cursor = conn.cursor()
            
            cursor.execute("SELECT * FROM projects WHERE project_id = ?", (data['project_id'],))
            project = cursor.fetchone()
            
            if not project:
                return jsonify({'error': 'Project not found'}), 404
            
            if project['status'] != 'completed':
                return jsonify({'error': 'Project is not completed'}), 400
            
            cursor.execute("""
                UPDATE projects 
                SET status = 'in_progress', updated_at = CURRENT_TIMESTAMP 
                WHERE project_id = ?
            """, (data['project_id'],))
            
            cursor.execute("""
                UPDATE milestones 
                SET status = 'in_progress', progress = 50 
                WHERE project_id = ? AND status = 'completed'
            """, (data['project_id'],))
            
            cursor.execute('''
                INSERT INTO notifications (user_id, project_id, notification_type, title, message)
                VALUES (?, ?, 'milestone', 'Project Reopened', ?)
            ''', (project['user_id'], data['project_id'], 'Project has been reopened and marked as in progress.'))
            
            cursor.execute('''
                INSERT INTO activities (project_id, activity_type, description)
                VALUES (?, 'system', 'Project marked as not completed')
            ''', (data['project_id'],))
        
        return jsonify({
            'success': True,
            'message': 'Project reopened'
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@project_bp.route('/start-project', methods=['POST'])
def start_project():
    """Start a project (change status to in_progress)"""
    data = request.json
    
    if not data.get('project_id'):
        return jsonify({'error': 'project_id is required'}), 400
    
    try:
        from app.database import get_db
        
        with get_db() as conn:
            cursor = conn.cursor()
            
            cursor.execute("SELECT * FROM projects WHERE project_id = ?", (data['project_id'],))
            project = cursor.fetchone()
            
            if not project:
                return jsonify({'error': 'Project not found'}), 404
            
            cursor.execute("""
                UPDATE projects 
                SET status = 'in_progress', updated_at = CURRENT_TIMESTAMP 
                WHERE project_id = ?
            """, (data['project_id'],))
            
            cursor.execute("""
                INSERT OR IGNORE INTO project_tracking 
                (project_id, current_day, overall_progress, status)
                VALUES (?, 1, 0, 'in_progress')
            """, (data['project_id'],))
            
            cursor.execute('''
                INSERT INTO notifications (user_id, project_id, notification_type, title, message)
                VALUES (?, ?, 'milestone', 'Project Started', ?)
            ''', (project['user_id'], data['project_id'], 'Your project has started. Good luck!'))
            
            cursor.execute('''
                INSERT INTO activities (project_id, activity_type, description)
                VALUES (?, 'milestone', 'Project started')
            ''', (data['project_id'],))
        
        return jsonify({
            'success': True,
            'message': 'Project started'
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500
