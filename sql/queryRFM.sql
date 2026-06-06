SELECT c.CodigoCliente, CASE WHEN sn.RazonSocial IS NOT NULL THEN sn.RazonSocial 
ELSE CONCAT(sn.PrimerNombre, ' ', sn.PrimerApellido) END AS NombreCliente,
COUNT(DISTINCT ot.NumeroOrden) AS Frecuencia,
DATEDIFF(DAY, MAX(ct.FechaCita),(SELECT MAX(FechaCita) FROM Cita)) AS Proximidad, 
SUM(FacturasUnicas.ValorTotal) AS ValorMonetario
FROM SocioNegocio AS sn 
INNER JOIN Cliente AS c 
ON sn.CodigoSocio = c.CodigoSocio
INNER JOIN Cita AS ct 
ON c.CodigoCliente = ct.CodigoCliente
INNER JOIN OrdeDeTrabajo AS ot 
ON ct.NumeroCita = ot.NumeroCita
INNER JOIN ( SELECT DISTINCT dmo.NumeroOrden, df.ValorTotal
FROM DetalleManoDeObra AS dmo 
INNER JOIN DocumentoFiscal AS df 
ON dmo.Serie = df.Serie
AND dmo.Numero = df.Numero 
AND dmo.CodigoTipoDocumentoFiscal = df.CodigoTipoDocumentoFiscal
) AS FacturasUnicas
ON ot.NumeroOrden = FacturasUnicas.NumeroOrden
GROUP BY c.CodigoCliente, sn.PrimerNombre, sn.PrimerApellido, sn.RazonSocial