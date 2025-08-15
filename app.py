from flask import Flask, request, jsonify
import stripe
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
stripe.api_key = os.getenv('STRIPE_SECRET_KEY')

@app.route('/create-payment-link', methods=['POST'])
def create_payment_link():
    try:
        data = request.json
        
        payment_link = stripe.PaymentLink.create(
            line_items=[{
                'price_data': {
                    'currency': data.get('currency', 'usd'),
                    'product_data': {
                        'name': data['product_name']
                    },
                    'unit_amount': data['amount'],
                },
                'quantity': 1,
            }],
            metadata={
                'customer_id': data.get('customer_id', '')
            }
        )
        
        return jsonify({
            'success': True,
            'payment_link': payment_link.url,
            'payment_link_id': payment_link.id,
            'metadata': {
                'customer_id': data.get('customer_id', '')
            }
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'API is running'})

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=False, host='0.0.0.0', port=port)