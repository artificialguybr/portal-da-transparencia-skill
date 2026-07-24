### AcordosLenienciaDTO
`id`:integer, `dataInicioAcordo`:string, `dataFimAcordo`:string, `orgaoResponsavel`:string, `situacaoAcordo`:string, `sancoes`:array<EmpresaSancionadaDTO>, `quantidade`:integer

### ApostilamentoDTO
`numero`:string, `descricao`:string, `dataInclusao`:string, `situacao`:string, `valor`:string

### AuxilioBrasilPagoDTO
`id`:integer, `dataMesCompetencia`:string, `dataMesReferencia`:string, `municipio`:MunicipioDTO, `beneficiarioAuxilioBrasil`:BeneficiarioDTO, `dataSaque`:string, `valorSaque`:number

### AuxilioEmergencialDTO
`id`:integer, `mesDisponibilizacao`:string, `beneficiario`:BeneficiarioDTO, `responsavelAuxilioEmergencial`:BeneficiarioDTO, `municipio`:MunicipioDTO, `situacaoAuxilioEmergencial`:string, `enquadramentoAuxilioEmergencial`:string, `valor`:number, `numeroParcela`:string

### BPCDTO
`id`:integer, `dataMesCompetencia`:string, `dataMesReferencia`:string, `beneficiario`:BeneficiarioBPCDTO, `municipio`:MunicipioDTO, `valor`:number, `concedidoJudicialmente`:boolean, `menor16anos`:boolean

### BeneficiarioBPCDTO
`cpfFormatado`:string, `nis`:string, `nome`:string, `cpfRepresentanteLegalFormatado`:string, `nisRepresentanteLegal`:string, `nomeRepresentanteLegal`:string

### BeneficiarioDTO
`cpfFormatado`:string, `nis`:string, `nome`:string

### BeneficioPorMunicipioDTO
`id`:integer, `dataReferencia`:string, `municipio`:MunicipioDTO, `tipo`:TipoBeneficioDTO, `valor`:number, `quantidadeBeneficiados`:integer

### BolsaFamiliaDTO
`id`:integer, `dataMesCompetencia`:string, `dataMesReferencia`:string, `titularBolsaFamilia`:BeneficiarioDTO, `municipio`:MunicipioDTO, `valor`:number, `quantidadeDependentes`:integer

### BolsaFamiliaPagoDTO
`id`:integer, `dataMesCompetencia`:string, `dataMesReferencia`:string, `municipio`:MunicipioDTO, `beneficiarioBolsaFamilia`:BeneficiarioDTO, `dataSaque`:string, `valorSaque`:number

### CadastroServidorDTO
`servidor`:ServidorAposentadoPensionistaDTO, `fichasCargoEfetivo`:array<FichaCargoEfetivoDTO>, `fichasFuncao`:array<FichaFuncaoDTO>, `fichasMilitar`:array<FichaMilitarDTO>, `fichasDemaisSituacoes`:array<FichaServidorCivilDTO>, `fichasAposentadoria`:array<FichaAposentadoriaDTO>, `fichasReformado`:array<FichaReformadoDTO>, `fichasPensaoCivil`:array<FichaPensaoCivilDTO>, `fichasPensaoMilitar`:array<FichaPensaoMilitarDTO>

### CargoBeneficiarioDTO
`codigoSIAPE`:string, `descricao`:string

### CartoesDTO
`id`:integer, `mesExtrato`:string, `dataTransacao`:string, `valorTransacao`:string, `tipoCartao`:IdCodigoDescricaoDTO, `estabelecimento`:PessoaDTO, `unidadeGestora`:UnidadeGestoraDTO, `portador`:BeneficiarioDTO

### CeafDTO
`id`:integer, `dataPublicacao`:string, `dataReferencia`:string, `punicao`:PunicaoDTO, `tipoPunicao`:TipoPunicaoDTO, `pessoa`:PessoaDTO, `orgaoLotacao`:OrgaoCeafDTO, `ufLotacaoPessoa`:UFLotacaoDTO, `cargoEfetivo`:string, `codigoCargoComissao`:string, `cargoComissao`:string, `fundamentacao`:array<CodigoDescricaoDTO>

### CeisDTO
`id`:integer, `dataReferencia`:string, `dataInicioSancao`:string, `dataFimSancao`:string, `dataPublicacaoSancao`:string, `dataTransitadoJulgado`:string, `dataOrigemInformacao`:string, `tipoSancao`:TipoSancaoDTO, `fonteSancao`:FonteSancaoDTO, `fundamentacao`:array<CodigoDescricaoDTO>, `orgaoSancionador`:OrgaoSancionadorDTO, `sancionado`:SancionadoDTO, `pessoa`:PessoaDTO, `textoPublicacao`:string, `linkPublicacao`:string, `detalhamentoPublicacao`:string, `numeroProcesso`:string, `abrangenciaDefinidaDecisaoJudicial`:string, `informacoesAdicionaisDoOrgaoSancionador`:string

### CepimDTO
`id`:integer, `dataReferencia`:string, `motivo`:string, `orgaoSuperior`:OrgaoDTO, `pessoaJuridica`:PessoaDTO, `convenio`:DimConvenioDTO

### CnepDTO
`id`:integer, `dataReferencia`:string, `dataInicioSancao`:string, `dataFimSancao`:string, `dataPublicacaoSancao`:string, `dataTransitadoJulgado`:string, `dataOrigemInformacao`:string, `tipoSancao`:TipoSancaoDTO, `fonteSancao`:FonteSancaoDTO, `fundamentacao`:array<CodigoDescricaoDTO>, `orgaoSancionador`:OrgaoSancionadorDTO, `sancionado`:SancionadoDTO, `valorMulta`:string, `pessoa`:PessoaDTO, `textoPublicacao`:string, `linkPublicacao`:string, `detalhamentoPublicacao`:string, `numeroProcesso`:string, `abrangenciaDefinidaDecisaoJudicial`:string, `informacoesAdicionaisDoOrgaoSancionador`:string

### CodigoDescricaoDTO
`codigo`:string, `descricao`:string

### CompraDTO
`numero`:string, `objeto`:string, `numeroProcesso`:string, `contatoResponsavel`:string

### ConsultaEmendasDTO
`codigoEmenda`:string, `ano`:integer, `tipoEmenda`:string, `autor`:string, `nomeAutor`:string, `numeroEmenda`:string, `localidadeDoGasto`:string, `funcao`:string, `subfuncao`:string, `valorEmpenhado`:string, `valorLiquidado`:string, `valorPago`:string, `valorRestoInscrito`:string, `valorRestoCancelado`:string, `valorRestoPago`:string

### ConsultaFavorecidosFinaisPorDocumentoDTO
`skFatDW`:integer, `codigoPagamento`:string, `codigoListaCredor`:string, `valorFinal`:string, `tipoOB`:string, `tipoDocumento`:string, `dataCarga`:string, `skPessoaFinal`:integer, `codigoFavorecidoFinal`:string, `nomeFavorecidoFinal`:string, `tipoFavorecidoFinal`:string, `ufFavorecidoFinal`:string, `municipioFavorecidoFinal`:string, `skPessoaDespesa`:integer, `codigoFavorecidoDespesa`:string, `nomeFavorecidoDespesa`:string, `tipoFavorecidoDespesa`:string, `codigoOrgaoSuperior`:string, `orgaoSuperior`:string, `codigoOrgaoVinculado`:string, `orgaoVinculado`:string, `codigoUnidadeGestora`:string, `unidadeGestora`:string

### ContratoDTO
`id`:integer, `numero`:string, `objeto`:string, `numeroProcesso`:string, `fundamentoLegal`:string, `compra`:CompraDTO, `situacaoContrato`:string, `modalidadeCompra`:string, `unidadeGestora`:UnidadeGestoraDTO, `unidadeGestoraCompras`:UnidadeGestoraDTO, `dataAssinatura`:string, `dataPublicacaoDOU`:string, `dataInicioVigencia`:string, `dataFimVigencia`:string, `fornecedor`:PessoaDTO, `valorInicialCompra`:number, `valorFinalCompra`:number

### ConvenioDTO
`id`:integer, `dataReferencia`:string, `dataInicioVigencia`:string, `dataFinalVigencia`:string, `dataPublicacao`:string, `dataUltimaLiberacao`:string, `dataConclusao`:string, `dimConvenio`:DimConvenioDTO, `situacao`:string, `convenente`:PessoaDTO, `localidadePessoa`:IdDescricaoDTO, `municipioConvenente`:MunicipioDTO, `orgao`:OrgaoDTO, `unidadeGestora`:UnidadeGestoraDTO, `subfuncao`:SubfuncaoDTO, `tipoInstrumento`:TipoInstrumentoDTO, `valor`:number, `valorLiberado`:number, `valorContrapartida`:number, `valorDaUltimaLiberacao`:number, `numeroProcesso`:string

### DespesaAnualPorFuncaoESubfuncaoDTO
`ano`:integer, `funcao`:string, `codigoFuncao`:string, `subfuncao`:string, `codigoSubfuncao`:string, `programa`:string, `codigoPrograma`:string, `acao`:string, `codigoAcao`:string, `empenhado`:string, `liquidado`:string, `pago`:string

### DespesaAnualPorOrgaoDTO
`ano`:integer, `orgao`:string, `codigoOrgao`:string, `orgaoSuperior`:string, `codigoOrgaoSuperior`:string, `empenhado`:string, `liquidado`:string, `pago`:string

### DespesaLiquidaAnualPorFuncaoESubfuncaoDTO
`ano`:integer, `funcao`:string, `codigoFuncao`:string, `subfuncao`:string, `codigoSubfuncao`:string, `programa`:string, `codigoPrograma`:string, `acao`:string, `codigoAcao`:string, `planoOrcamentario`:string, `idPlanoOrcamentario`:integer, `codigoPlanoOrcamentario`:string, `grupoDespesa`:string, `codigoGrupoDespesa`:string, `elementoDespesa`:string, `codigoElementoDespesa`:string, `modalidadeDespesa`:string, `codigoModalidadeDespesa`:string, `empenhado`:string, `liquidado`:string, `pago`:string

### DespesasPorDocumentoDTO
`data`:string, `documento`:string, `documentoResumido`:string, `observacao`:string, `funcao`:string, `subfuncao`:string, `programa`:string, `acao`:string, `subTitulo`:string, `localizadorGasto`:string, `fase`:string, `especie`:string, `favorecido`:string, `codigoFavorecido`:string, `nomeFavorecido`:string, `ufFavorecido`:string, `valor`:string, `codigoUg`:string, `ug`:string, `codigoUo`:string, `uo`:string, `codigoOrgao`:string, `orgao`:string, `codigoOrgaoSuperior`:string, `orgaoSuperior`:string, `categoria`:string, `grupo`:string, `elemento`:string, `modalidade`:string, `numeroProcesso`:string, `planoOrcamentario`:string, `autor`:string, `favorecidoIntermediario`:boolean, `favorecidoListaFaturas`:boolean

### DespesasPorPlanoOrcamentarioDTO
`id`:integer, `codigo`:string, `descricao`:string, `codUnidadeOrcamentaria`:string, `codigoFuncao`:string, `codigoSubFuncao`:string, `codigoPrograma`:string, `codigoAcao`:string, `codPOIdAcompanhamento`:string, `descPOIdAcompanhamento`:string, `numAno`:integer

### DetalhamentoDoGastoDTO
`codigoItemEmpenho`:string, `descricao`:string, `codigoSubelemento`:string, `descricaoSubelemento`:string, `valorAtual`:string, `sequencial`:integer

### DetalheNotaFiscalDTO
`notaFiscalDTO`:NotaFiscalDTO, `itensNotaFiscal`:array<ItemNotaFiscalDTO>, `eventosNotaFiscal`:array<EventoNotaFiscalDTO>

### DimConvenioDTO
`codigo`:string, `objeto`:string, `numero`:string

### DimFuncionalProgramaticaDTO
`id`:integer, `codigo`:string, `descricao`:string, `ano`:integer

### DimViagemDTO
`motivo`:string, `pcdp`:string, `ano`:integer, `numPcdp`:string, `justificativaUrgente`:string, `urgenciaViagem`:string

### DocumentoRelacionadoDTO
`data`:string, `fase`:string, `documento`:string, `documentoResumido`:string, `especie`:string, `orgaoSuperior`:string, `orgaoVinculado`:string, `unidadeGestora`:string, `elementoDespesa`:string, `favorecido`:string, `valor`:string

### DocumentoRelacionadoEmendaDTO
`id`:integer, `data`:string, `fase`:string, `codigoDocumento`:string, `codigoDocumentoResumido`:string, `especieTipo`:string, `tipoEmenda`:string

### EmpenhoComprasDTO
`empenho`:string, `empenhoResumido`:string, `dataEmissao`:string, `observacao`:string, `valor`:string

### EmpenhoImpactadoBasicoDTO
`empenho`:string, `subitem`:string, `empenhoResumido`:string, `valorLiquidado`:string, `valorPago`:string, `valorRestoInscrito`:string, `valorRestoCancelado`:string, `valorRestoPago`:string

### EmpresaHabilitadaBeneficioFiscalDTO
`fruicaoVigente`:string, `dataInicioFruicao`:string, `dataFimFruicao`:string, `cnpj`:string, `beneficiario`:string, `nomeFantasia`:string, `uf`:string, `codigoIBGEMunicipio`:string, `municipio`:string, `cnaeCodigoGrupo`:string, `cnaeCodigoClasse`:string, `cnaeCodigoSubClasse`:string, `cnaeNomeClasse`:string, `cnaeDivisao`:string, `beneficioFiscal`:string, `descricao`:string, `fundamentoLegal`:string

### EmpresaImuneIsentaDTO
`cnpj`:string, `beneficiario`:string, `nomeFantasia`:string, `uf`:string, `codigoIBGEMunicipio`:string, `municipio`:string, `cnaeCodigoGrupo`:string, `cnaeCodigoClasse`:string, `cnaeCodigoSubClasse`:string, `cnaeNomeClasse`:string, `cnaeDivisao`:string, `tipoEntidade`:string, `beneficioFiscal`:string

### EmpresaSancionadaDTO
`nomeInformadoOrgaoResponsavel`:string, `razaoSocial`:string, `nomeFantasia`:string, `cnpj`:string, `cnpjFormatado`:string

### EventoNotaFiscalDTO
`dataEvento`:string, `tipoEvento`:string, `evento`:string, `motivo`:string

### FichaAposentadoriaDTO
`nome`:string, `cpfDescaracterizado`:string, `matriculaDescaracterizada`:string, `dataPublicacaoDocumentoIngressoServicoPublico`:string, `diplomaLegal`:string, `jornadaTrabalho`:string, `regimeJuridico`:string, `situacaoServidor`:string, `afastamentos`:array<string>, `orgaoSuperiorLotacao`:string, `orgaoLotacao`:string, `uorgLotacao`:string, `orgaoServidorLotacao`:string, `dataIngressoOrgao`:string, `dataIngressoServicoPublico`:string, `formaIngresso`:string, `dataIngressoCargo`:string, `cargo`:string, `tipoAposentadoria`:string, `fundamentacaoAposentadoria`:string, `dataAposentadoria`:string

### FichaCargoEfetivoDTO
`nome`:string, `cpfDescaracterizado`:string, `matriculaDescaracterizada`:string, `dataPublicacaoDocumentoIngressoServicoPublico`:string, `diplomaLegal`:string, `jornadaTrabalho`:string, `regimeJuridico`:string, `situacaoServidor`:string, `afastamentos`:array<string>, `orgaoSuperiorLotacao`:string, `orgaoLotacao`:string, `uorgLotacao`:string, `orgaoServidorLotacao`:string, `dataIngressoOrgao`:string, `dataIngressoServicoPublico`:string, `orgaoSuperiorExercicio`:string, `orgaoExercicio`:string, `orgaoServidorExercicio`:string, `uorgExercicio`:string, `cargo`:string, `classeCargo`:string, `padraoCargo`:string, `nivelCargo`:string, `dataIngressoCargo`:string, `formaIngresso`:string, `ufExercicio`:string

### FichaFuncaoDTO
`nome`:string, `cpfDescaracterizado`:string, `matriculaDescaracterizada`:string, `dataPublicacaoDocumentoIngressoServicoPublico`:string, `diplomaLegal`:string, `jornadaTrabalho`:string, `regimeJuridico`:string, `situacaoServidor`:string, `afastamentos`:array<string>, `orgaoSuperiorLotacao`:string, `orgaoLotacao`:string, `uorgLotacao`:string, `orgaoServidorLotacao`:string, `dataIngressoOrgao`:string, `dataIngressoServicoPublico`:string, `orgaoSuperiorExercicio`:string, `orgaoExercicio`:string, `uorgExercicio`:string, `orgaoServidorExercicio`:string, `funcao`:string, `atividade`:string, `opcaoFuncao`:string, `dataIngressoFuncao`:string, `ufExercicio`:string

### FichaMilitarDTO
`nome`:string, `cpfDescaracterizado`:string, `matriculaDescaracterizada`:string, `dataPublicacaoDocumentoIngressoServicoPublico`:string, `diplomaLegal`:string, `jornadaTrabalho`:string, `regimeJuridico`:string, `situacaoServidor`:string, `afastamentos`:array<string>, `orgaoSuperior`:string, `orgao`:string, `orgaoServidorLotacao`:string, `cargo`:string, `dataIngressoOrgao`:string

### FichaPensaoCivilDTO
`nome`:string, `cpfDescaracterizado`:string, `matriculaDescaracterizada`:string, `dataPublicacaoDocumentoIngressoServicoPublico`:string, `diplomaLegal`:string, `jornadaTrabalho`:string, `regimeJuridico`:string, `situacaoServidor`:string, `afastamentos`:array<string>, `orgaoSuperiorLotacao`:string, `orgaoLotacao`:string, `uorgLotacao`:string, `orgaoServidorLotacao`:string, `dataIngressoOrgao`:string, `dataIngressoServicoPublico`:string, `formaIngresso`:string, `dataIngressoCargo`:string, `cargo`:string, `tipoPensao`:string, `fundamentacaoPensao`:string, `dataInicioPensao`:string, `proporcaoPensao`:string, `representanteLegal`:string, `cpfRepresentanteLegal`:string, `nomeInstituidor`:string, `cpfInstituidor`:string

### FichaPensaoMilitarDTO
`nome`:string, `cpfDescaracterizado`:string, `matriculaDescaracterizada`:string, `dataPublicacaoDocumentoIngressoServicoPublico`:string, `diplomaLegal`:string, `jornadaTrabalho`:string, `regimeJuridico`:string, `situacaoServidor`:string, `afastamentos`:array<string>, `orgaoSuperior`:string, `orgao`:string, `orgaoServidorLotacao`:string, `cargo`:string, `dataIngressoOrgao`:string, `tipoPensao`:string, `fundamentacaoPensao`:string, `dataInicioPensao`:string, `proporcaoPensao`:string, `representanteLegal`:string, `cpfRepresentanteLegal`:string, `nomeInstituidor`:string, `cpfInstituidor`:string

### FichaReformadoDTO
`nome`:string, `cpfDescaracterizado`:string, `matriculaDescaracterizada`:string, `dataPublicacaoDocumentoIngressoServicoPublico`:string, `diplomaLegal`:string, `jornadaTrabalho`:string, `regimeJuridico`:string, `situacaoServidor`:string, `afastamentos`:array<string>, `orgaoSuperior`:string, `orgao`:string, `orgaoServidorLotacao`:string, `cargo`:string, `dataIngressoOrgao`:string, `tipoAposentadoria`:string, `fundamentacaoAposentadoria`:string, `dataReforma`:string

### FichaServidorCivilDTO
`nome`:string, `cpfDescaracterizado`:string, `matriculaDescaracterizada`:string, `dataPublicacaoDocumentoIngressoServicoPublico`:string, `diplomaLegal`:string, `jornadaTrabalho`:string, `regimeJuridico`:string, `situacaoServidor`:string, `afastamentos`:array<string>, `orgaoSuperiorLotacao`:string, `orgaoLotacao`:string, `uorgLotacao`:string, `orgaoServidorLotacao`:string, `dataIngressoOrgao`:string, `dataIngressoServicoPublico`:string

### FonteSancaoDTO
`nomeExibicao`:string, `telefoneContato`:string, `enderecoContato`:string

### FuncaoBeneficiarioDTO
`codigoSIAPE`:string, `descricao`:string

### FuncaoDTO
`codigoFuncao`:string, `descricaoFuncao`:string

### FuncaoServidorDTO
`codigoFuncaoCargo`:string, `descricaoFuncaoCargo`:string

### FuncionalProgramaticaDTO
`id`:integer, `codigoFuncao`:string, `codigoSubfuncao`:string, `codigoPrograma`:string, `codigoAcao`:string, `ano`:integer

### HistoricoSubItemEmpenhoDTO
`data`:string, `operacao`:string, `quantidade`:string, `valorUnitario`:string, `valorTotal`:string

### HonorariosAdvocaticiosDTO
`mesReferencia`:string, `valor`:number, `mensagemMesReferencia`:string, `valorFormatado`:string

### IdCodigoDescricaoDTO
`id`:integer, `codigo`:string, `descricao`:string

### IdDescricaoDTO
`id`:integer, `descricao`:string

### ImovelFuncionalDTO
`id`:integer, `dataReferencia`:string, `orgaoResponsavel`:OrgaoResponsavelDTO, `situacao`:IdDescricaoDTO, `regiao`:IdDescricaoDTO, `endereco`:string, `cep`:string

### ItemContratadoDTO
`numero`:string, `descricao`:string, `quantidade`:integer, `valor`:string, `descComplementarItemCompra`:string

### ItemLicitacaoDTO
`codigoItemCompra`:string, `numero`:string, `descricao`:string, `quantidade`:integer, `valor`:string, `cpfCnpjVencedor`:string, `tipoPessoa`:string, `idVencedor`:string, `nome`:string, `descComplementarItemCompra`:string, `descUnidadeFornecimento`:string

### ItemNotaFiscalDTO
`numeroProduto`:string, `descricaoProdutoServico`:string, `codigoNcmSh`:string, `ncmSh`:string, `cfop`:string, `quantidade`:string, `unidade`:string, `valorUnitario`:string, `valor`:string

### JetomDTO
`descricao`:string, `valor`:number, `mesReferencia`:string

### LicitacaoDTO
`id`:integer, `licitacao`:CompraDTO, `dataResultadoCompra`:string, `dataAbertura`:string, `dataReferencia`:string, `dataPublicacao`:string, `situacaoCompra`:string, `modalidadeLicitacao`:string, `instrumentoLegal`:string, `valor`:number, `municipio`:MunicipioDTO, `unidadeGestora`:UnidadeGestoraDTO

### MovimentacaoLiquidaCovidDTO
`mesAno`:integer, `codigoFuncao`:string, `funcao`:string, `codigoSubfuncao`:string, `subfuncao`:string, `codigoPrograma`:string, `programa`:string, `codigoAcao`:string, `acao`:string, `idPlanoOrcamentario`:integer, `codigoPlanoOrcamentario`:string, `planoOrcamentario`:string, `codigoGrupoDespesa`:string, `grupoDespesa`:string, `codigoElementoDespesa`:string, `elementoDespesa`:string, `codigoModalidadeDespesa`:string, `modalidadeDespesa`:string, `empenhado`:string, `pago`:string, `liquidado`:string

### MunicipioDTO
`codigoIBGE`:string, `nomeIBGE`:string, `codigoRegiao`:string, `nomeRegiao`:string, `pais`:string, `uf`:UFDTO

### NotaFiscalDTO
`id`:integer, `codigoOrgaoSuperiorDestinatario`:string, `orgaoSuperiorDestinatario`:string, `codigoOrgaoDestinatario`:string, `orgaoDestinatario`:string, `nomeFornecedor`:string, `cnpjFornecedor`:string, `municipioFornecedor`:string, `chaveNotaFiscal`:string, `valorNotaFiscal`:string, `tipoEventoMaisRecente`:string, `dataTipoEventoMaisRecente`:string, `dataEmissao`:string, `numero`:integer, `serie`:integer

### NovoBolsaFamiliaPagoDTO
`id`:integer, `dataMesCompetencia`:string, `dataMesReferencia`:string, `municipio`:MunicipioDTO, `beneficiarioNovoBolsaFamilia`:BeneficiarioDTO, `valorSaque`:number

### OrgaoCeafDTO
`siglaDaPasta`:string, `sigla`:string, `nome`:string, `nomeSemAcento`:string

### OrgaoDTO
`nome`:string, `codigoSIAFI`:string, `cnpj`:string, `sigla`:string, `descricaoPoder`:string, `orgaoMaximo`:OrgaoMaximoDTO

### OrgaoMaximoDTO
`codigo`:string, `sigla`:string, `nome`:string

### OrgaoResponsavelDTO
`nome`:string, `codigoSIAFI`:string

### OrgaoSancionadorDTO
`nome`:string, `siglaUf`:string, `poder`:string, `esfera`:string

### OrgaoServidorDTO
`codigo`:string, `nome`:string, `sigla`:string, `codigoOrgaoVinculado`:string, `nomeOrgaoVinculado`:string

### OrgaoVinculadoDTO
`codigoSIAFI`:string, `cnpj`:string, `sigla`:string, `nome`:string

### PEPDTO
`cpf`:string, `nome`:string, `sigla_funcao`:string, `descricao_funcao`:string, `nivel_funcao`:string, `cod_orgao`:string, `nome_orgao`:string, `dt_inicio_exercicio`:string, `dt_fim_exercicio`:string, `dt_fim_carencia`:string

### ParticipanteLicitacaoDTO
`tipoParticipante`:string, `idParticipante`:string, `cpfCnpj`:string, `nome`:string

### PensionistaRepresentanteDTO
`id`:integer, `cpfFormatado`:string, `nome`:string

### PermissionarioDTO
`id`:integer, `dataReferencia`:string, `orgaoResponsavel`:OrgaoResponsavelDTO, `dataInicioOcupacao`:string, `pessoaPermissionario`:PessoaDTO, `permissionario`:BeneficiarioDTO, `orgaoPermissionario`:string, `cargo`:string, `valorPagoMes`:number

### PessoaDTO
`id`:integer, `cpfFormatado`:string, `cnpjFormatado`:string, `numeroInscricaoSocial`:string, `nome`:string, `razaoSocialReceita`:string, `nomeFantasiaReceita`:string, `tipo`:string

### PessoaFisicaDTO
`cpf`:string, `nome`:string, `nis`:string, `favorecidoDespesas`:boolean, `servidor`:boolean, `beneficiarioDiarias`:boolean, `permissionario`:boolean, `contratado`:boolean, `sancionadoCEIS`:boolean, `sancionadoCNEP`:boolean, `sancionadoCEAF`:boolean, `portadorCPDC`:boolean, `portadorCPGF`:boolean, `favorecidoBolsaFamilia`:boolean, `favorecidoPeti`:boolean, `favorecidoSafra`:boolean, `favorecidoSeguroDefeso`:boolean, `favorecidoBpc`:boolean, `favorecidoTransferencias`:boolean, `favorecidoCPCC`:boolean, `favorecidoCPDC`:boolean, `favorecidoCPGF`:boolean, `participanteLicitacao`:boolean, `servidorInativo`:boolean, `pensionistaOuRepresentanteLegal`:boolean, `instituidorPensao`:boolean, `auxilioEmergencial`:boolean, `favorecidoAuxilioBrasil`:boolean, `favorecidoNovoBolsaFamilia`:boolean, `favorecidoAuxilioReconstrucao`:boolean

### PessoaJuridicaDTO
`cnpj`:string, `razaoSocial`:string, `nomeFantasia`:string, `favorecidoDespesas`:boolean, `possuiContratacao`:boolean, `convenios`:boolean, `favorecidoTransferencias`:boolean, `sancionadoCEPIM`:boolean, `sancionadoCEIS`:boolean, `sancionadoCNEP`:boolean, `sancionadoCEAF`:boolean, `participanteLicitacao`:boolean, `emitiuNFe`:boolean, `beneficiadoRenunciaFiscal`:boolean, `isentoImuneRenunciaFiscal`:boolean, `habilitadoRenunciaFiscal`:boolean

### PessoaRecursosRecebidosUGMesDesnormalizadaDTO
`anoMes`:integer, `codigoPessoa`:string, `nomePessoa`:string, `tipoPessoa`:string, `municipioPessoa`:string, `siglaUFPessoa`:string, `codigoUG`:string, `nomeUG`:string, `codigoOrgao`:string, `nomeOrgao`:string, `codigoOrgaoSuperior`:string, `nomeOrgaoSuperior`:string, `valor`:number

### PetiDTO
`id`:integer, `beneficiarioPeti`:BeneficiarioDTO, `dataDisponibilizacaoRecurso`:string, `dataMesReferencia`:string, `municipio`:MunicipioDTO, `situacao`:string, `valor`:number

### PunicaoDTO
`cpfPunidoFormatado`:string, `nomePunido`:string, `portaria`:string, `processo`:string, `paginaDOU`:string, `secaoDOU`:string

### RemuneracaoDTO
`skMesReferencia`:string, `mesAno`:string, `valorTotalRemuneracaoAposDeducoes`:string, `valorTotalRemuneracaoDolarAposDeducoes`:string, `valorTotalJetons`:string, `valorTotalHonorariosAdvocaticios`:string, `rubricas`:array<RubricaDTO>, `jetons`:array<JetomDTO>, `honorariosAdvocaticios`:array<HonorariosAdvocaticiosDTO>, `observacoes`:array<string>, `remuneracaoBasicaBruta`:string, `remuneracaoBasicaBrutaDolar`:string, `abateRemuneracaoBasicaBruta`:string, `abateRemuneracaoBasicaBrutaDolar`:string, `gratificacaoNatalina`:string, `gratificacaoNatalinaDolar`:string, `abateGratificacaoNatalina`:string, `abateGratificacaoNatalinaDolar`:string, `ferias`:string, `feriasDolar`:string, `outrasRemuneracoesEventuais`:string, `outrasRemuneracoesEventuaisDolar`:string, `impostoRetidoNaFonte`:string, `impostoRetidoNaFonteDolar`:string, `previdenciaOficial`:string, `previdenciaOficialDolar`:string, `outrasDeducoesObrigatorias`:string, `outrasDeducoesObrigatoriasDolar`:string, `pensaoMilitar`:string, `pensaoMilitarDolar`:string, `fundoSaude`:string, `fundoSaudeDolar`:string, `taxaOcupacaoImovelFuncional`:string, `taxaOcupacaoImovelFuncionalDolar`:string, `verbasIndenizatoriasCivil`:string, `verbasIndenizatoriasCivilDolar`:string, `verbasIndenizatoriasMilitar`:string, `verbasIndenizatoriasMilitarDolar`:string, `verbasIndenizatoriasReferentesPDV`:string, `verbasIndenizatoriasReferentesPDVDolar`:string, `remuneracaoEmpresaPublica`:boolean, `existeValorMes`:boolean, `mesAnoPorExtenso`:string, `verbasIndenizatorias`:string, `verbasIndenizatoriasDolar`:string

### RenunciaDTO
`ano`:integer, `valorRenunciado`:number, `tipoRenuncia`:string, `descricaoBeneficioFiscal`:string, `descricaoFundamentoLegal`:string, `tributo`:string, `formaTributacao`:string, `cnpj`:string, `razaoSocial`:string, `nomeFantasia`:string, `cnaeCodigoGrupo`:string, `cnaeCodigoClasse`:string, `cnaeCodigoSubClasse`:string, `cnaeNomeClasse`:string, `cnaeDivisao`:string, `uf`:string, `municipio`:string, `codigoIBGE`:string

### RubricaDTO
`codigo`:string, `descricao`:string, `valor`:number, `skMesReferencia`:string, `valorDolar`:number

### SafraDTO
`id`:integer, `beneficiarioSafra`:BeneficiarioDTO, `dataMesReferencia`:string, `municipio`:MunicipioDTO, `valor`:number

### SancionadoDTO
`nome`:string, `codigoFormatado`:string

### SeguroDefesoDTO
`id`:integer, `pessoaSeguroDefeso`:BeneficiarioDTO, `municipio`:MunicipioDTO, `portaria`:string, `dataMesReferencia`:string, `dataSaque`:string, `dataEmissaoParcela`:string, `situacao`:string, `rgp`:string, `parcela`:string, `valor`:number

### ServidorAposentadoPensionistaDTO
`id`:integer, `idServidorAposentadoPensionista`:integer, `pessoa`:PessoaDTO, `situacao`:string, `orgaoServidorLotacao`:OrgaoServidorDTO, `orgaoServidorExercicio`:OrgaoServidorDTO, `estadoExercicio`:UFDTO, `tipoServidor`:string, `funcao`:FuncaoServidorDTO, `servidorInativoInstuidorPensao`:ServidorInativoDTO, `pensionistaRepresentante`:PensionistaRepresentanteDTO, `codigoMatriculaFormatado`:string, `flagAfastado`:integer

### ServidorInativoDTO
`id`:integer, `cpfFormatado`:string, `nome`:string

### ServidorPorOrgaoDTO
`qntPessoas`:integer, `qntVinculos`:integer, `skSituacao`:integer, `descSituacao`:string, `skTipoVinculo`:integer, `descTipoVinculo`:string, `skTipoServidor`:integer, `descTipoServidor`:string, `licenca`:integer, `codOrgaoExercicioSiape`:string, `nomOrgaoExercicioSiape`:string, `codOrgaoSuperiorExercicioSiape`:string, `nomOrgaoSuperiorExercicioSiape`:string

### ServidorRemuneracaoDTO
`servidor`:ServidorAposentadoPensionistaDTO, `remuneracoesDTO`:array<RemuneracaoDTO>

### SubfuncaoDTO
`codigoSubfuncao`:string, `descricaoSubfuncap`:string, `funcao`:FuncaoDTO

### TermoAditivoDTO
`numero`:string, `dataPublicacao`:string, `objetoAditivo`:string

### TipoBeneficioDTO
`id`:integer, `descricao`:string, `descricaoDetalhada`:string

### TipoInstrumentoDTO
`id`:integer, `codigo`:string, `descricao`:string

### TipoPunicaoDTO
`descricao`:string

### TipoSancaoDTO
`descricaoResumida`:string, `descricaoPortal`:string

### TransferenciaCoronavirusDTO
`mesAno`:integer, `tipoTransferencia`:string, `codigoOrgao`:string, `orgao`:string, `tipoFavorecido`:string, `codigoFavorecido`:string, `favorecido`:string, `codigoFuncao`:string, `funcao`:string, `codigoPrograma`:string, `programa`:string, `codigoAcao`:string, `acao`:string, `codigoGrupoDespesa`:string, `grupoDespesa`:string, `codigoModalidadeAplicacaoDespesa`:string, `modalidadeAplicacaoDespesa`:string, `codigoElementoDespesa`:string, `elementoDespesa`:string, `valor`:string

### UFDTO
`sigla`:string, `nome`:string

### UFLotacaoDTO
`codigoIBGE`:string, `codigoCNPJEstado`:string, `populacao`:integer, `uf`:UFDTO

### UnidadeGestoraDTO
`codigo`:string, `nome`:string, `descricaoPoder`:string, `orgaoVinculado`:OrgaoVinculadoDTO, `orgaoMaximo`:OrgaoMaximoDTO

### ViagemDTO
`id`:integer, `viagem`:DimViagemDTO, `situacao`:string, `beneficiario`:BeneficiarioDTO, `cargo`:CargoBeneficiarioDTO, `funcao`:FuncaoBeneficiarioDTO, `tipoViagem`:string, `orgao`:OrgaoDTO, `orgaoPagamento`:OrgaoDTO, `unidadeGestoraResponsavel`:UnidadeGestoraDTO, `dataInicioAfastamento`:string, `dataFimAfastamento`:string, `valorTotalRestituicao`:number, `valorTotalTaxaAgenciamento`:number, `valorMulta`:number, `valorTotalDiarias`:number, `valorTotalPassagem`:number, `valorTotalViagem`:number, `valorTotalDevolucao`:number
