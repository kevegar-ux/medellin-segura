const data = require('../data/datos_agregados.json');
module.exports = (req,res) => {
  if (req.method !== 'GET') {res.setHeader('Allow','GET');return res.status(405).json({error:'Método no permitido'});}
  res.setHeader('Cache-Control','public, max-age=60, s-maxage=600, stale-while-revalidate=86400');
  return res.status(200).json(data);
};
