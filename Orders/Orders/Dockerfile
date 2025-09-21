FROM mcr.microsoft.com/dotnet/aspnet:9.0-alpine3.22 AS base
USER $APP_UID
WORKDIR /app
EXPOSE 8080
EXPOSE 8081

FROM mcr.microsoft.com/dotnet/sdk:9.0-alpine3.22 AS build
ARG BUILD_CONFIGURATION=Release
WORKDIR /src
COPY ["Orders/Orders.csproj", "Orders/"]
COPY ["Orders.Application/Orders.Application.csproj", "Orders.Application/"]
COPY ["Orders.Domain/Orders.Domain.csproj", "Orders.Domain/"]
COPY ["Orders.Infrastructure/Orders.Infrastructure.csproj", "Orders.Infrastructure/"]
RUN dotnet restore "Orders/Orders.csproj"
COPY . .
WORKDIR "/src/Orders"
RUN dotnet build "./Orders.csproj" -c $BUILD_CONFIGURATION -o /app/build

FROM build AS publish
ARG BUILD_CONFIGURATION=Release
RUN dotnet publish "./Orders.csproj" -c $BUILD_CONFIGURATION -o /app/publish /p:UseAppHost=false

WORKDIR /src
ENV OTEL_DOTNET_AUTO_HOME=/otel-ai
ADD https://github.com/open-telemetry/opentelemetry-dotnet-instrumentation/releases/download/v1.12.0/otel-dotnet-auto-install.sh otel-dotnet-auto-install.sh
ENV VERSION=v1.12.0
RUN sh otel-dotnet-auto-install.sh

FROM base AS final
WORKDIR /app
ENV OTEL_DOTNET_AUTO_HOME=/otel-ai
COPY --from=publish $OTEL_DOTNET_AUTO_HOME $OTEL_DOTNET_AUTO_HOME
COPY --from=publish /app/publish .

ENV DOTNET_RUNNING_IN_CONTAINER=true
ENV CORECLR_ENABLE_PROFILING=1 \
    CORECLR_PROFILER={918728DD-259F-4A6A-AC2B-B85E1B658318} \
    CORECLR_PROFILER_PATH=/otel-ai/linux-musl-x64/OpenTelemetry.AutoInstrumentation.Native.so \
    DOTNET_ADDITIONAL_DEPS=/otel-ai/AdditionalDeps \
    DOTNET_SHARED_STORE=/otel-ai/store \
    DOTNET_STARTUP_HOOKS=/otel-ai/net/OpenTelemetry.AutoInstrumentation.StartupHook.dll \
    OTEL_DOTNET_AUTO_HOME=/otel-ai \
    OTEL_DOTNET_AUTO_TRACES_ADDITIONAL_SOURCES=* \
    OTEL_DOTNET_AUTO_METRICS_ADDITIONAL_SOURCES=* \
    OTEL_DOTNET_AUTO_INTEGRATIONS_FILE=/otel-ai/integrations.json
ENTRYPOINT ["dotnet", "Orders.dll"]
