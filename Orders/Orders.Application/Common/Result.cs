namespace Orders.Application.Common;

public class Result<T>
{
    public bool Success { get; set; }
    public T? Value { get; set; }
    public string? Error { get; set; }

    public static Result<T> Ok(T value)
    {
        return new Result<T> { Success = true, Value = value };
    }

    public static Result<T> Fail(string error)
    {
        return new Result<T> { Success = false, Error = error };
    }
}