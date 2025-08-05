from flask import Blueprint, request, jsonify
from .models import Musica
from . import db

api = Blueprint('api', __name__)

# Endpoint 1 - Listar y filtrar canciones
@api.route('/musica', methods=['GET'])
def obtener_musica():
    artista = request.args.get('artista')
    cancion = request.args.get('cancion')

    query = Musica.query.filter_by(activo=True)
    if artista:
        query = query.filter(Musica.artista.like(f"%{artista}%"))
    if cancion:
        query = query.filter(Musica.cancion.like(f"%{cancion}%"))

    resultado = [{
        'id': m.id,
        'cancion': m.cancion,
        'artista': m.artista,
        'album': m.album,
        'anio': m.anio,
        'duracion': m.duracion,
        'fecha_lanzamiento': m.fecha_lanzamiento.strftime('%Y-%m-%d') if m.fecha_lanzamiento else None,
        'hora_estreno': m.hora_estreno.strftime('%H:%M:%S') if m.hora_estreno else None,
        'descripcion': m.descripcion,
        'email_contacto': m.email_contacto
    } for m in query.all()]

    return jsonify(resultado)

# Endpoint 2 - Baja lógica
@api.route('/musica/<int:id>', methods=['DELETE'])
def baja_logica(id):
    cancion = Musica.query.get_or_404(id)
    cancion.activo = False
    db.session.commit()
    return jsonify({'mensaje': f'La canción con id {id} fue dada de baja lógicamente.'})
