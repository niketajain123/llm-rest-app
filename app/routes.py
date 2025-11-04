from flask import Flask, request, jsonify, Blueprint
from app.llm_client import query_llm
from app.utils import validate_params
import logging

api_blueprint = Blueprint('api',__name__)
@api_blueprint.route('/generate', methods=['GET','PUT'])
def generate():
    if request.method == 'GET':
        prompt = request.args.get('prompt')
        temperature = float(request.args.get('temperature',0.7))
        top_p = float(request.args.get('top_p',0.9))
        # top_k = int(request.args.get('top_k',50))
    else : 
        data = request.get_json()
        prompt = data.get('prompt')
        temperature = float(data.get('temperature',0.7))
        top_p = float(data.get('top_p',0.9))
        # top_k = int(data.get('top_k',50))
    
    
    logging.info(f"Received prompt: {prompt}")
    logging.info(f"Parameters - temperature: {temperature}, top_p: {top_p}")


    if not validate_params(prompt,temperature,top_p):
        return jsonify({'error':'Invalid parameters'}),400
    
    try:
        response=query_llm(prompt, temperature, top_p)
        logging.info(f"LLM response: {response}")
        return jsonify({'response':response})
    except Exception as e:
        logging.error(f"Error while querying LLM: {str(e)}")
        return jsonify({'error':str(e)}),500